from __future__ import annotations

import logging
from typing import Iterable
from uuid import UUID

import psycopg
from pgvector.psycopg import register_vector

from backend.config import get_settings
from backend.utils.retry import default_retry

logger = logging.getLogger(__name__)


def _clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


class VectorStore:
    def __init__(self) -> None:
        self._settings = get_settings()

    def _connect(self):
        conn = psycopg.connect(self._settings.alloydb_dsn, autocommit=True)
        register_vector(conn)
        return conn

    @default_retry()
    def upsert_embedding(self, *, entity_type: str, entity_id: str, vector: list[float]) -> str:
        # entity_id và vector chiều dài phải đúng 768 khi thật.
        embedding_id = str(UUID(entity_id))

        sql = """
        INSERT INTO embeddings (id, entity_type, entity_id, vector, created_at)
        VALUES (%(id)s, %(entity_type)s, %(entity_id)s, %(vector)s, NOW())
        ON CONFLICT (id) DO UPDATE
        SET entity_type = EXCLUDED.entity_type,
            entity_id = EXCLUDED.entity_id,
            vector = EXCLUDED.vector;
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    {"id": embedding_id, "entity_type": entity_type, "entity_id": UUID(entity_id), "vector": vector},
                )

        return embedding_id

    @default_retry()
    def similarity_match_score(self, *, user_vector: list[float], job_vectors: list[tuple[str, list[float]]]) -> list[tuple[str, float]]:
        # Fallback local: tính cosine similarity bằng SQL là tốt hơn, nhưng để an toàn khi thiếu vector op,
        # ta tính trong DB bằng cách tạo temp values cũng phức tạp => dùng python chỉ khi gọi ít.
        # Ở Phase 2 thật, nên thay bằng query pgvector.
        import numpy as np

        user = np.array(user_vector, dtype=np.float32)
        user_norm = np.linalg.norm(user) + 1e-12

        results: list[tuple[str, float]] = []
        for job_id, vec in job_vectors:
            v = np.array(vec, dtype=np.float32)
            denom = (np.linalg.norm(v) + 1e-12) * user_norm
            cosine = float(user.dot(v) / denom) if denom != 0 else 0.0
            score = _clamp((cosine + 1) / 2 * 100, 0, 100)  # map [-1..1] => [0..100]
            results.append((job_id, score))
        results.sort(key=lambda x: x[1], reverse=True)
        return results

    @default_retry()
    def match_jobs_by_user_vector(self, *, user_id: str, user_vector: list[float], min_score: float = 80) -> list[tuple[str, float]]:
        # Chỉ dùng khi user_id/job_id là UUID đúng schema.
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT entity_id::text AS job_id,
                           GREATEST(0, LEAST(100, ((1 - (vector <=> %(query_vector)s)) * 100)))::float AS match_score
                    FROM embeddings
                    WHERE entity_type = 'job'
                    ORDER BY vector <=> %(query_vector)s
                    LIMIT 50
                    """,
                    {"query_vector": user_vector},
                )
                rows = cur.fetchall()

        filtered = [(job_id, float(score)) for job_id, score in rows if float(score) >= min_score]
        filtered.sort(key=lambda x: x[1], reverse=True)
        return filtered

