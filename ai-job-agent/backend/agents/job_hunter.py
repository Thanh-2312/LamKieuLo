from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import numpy as np

from backend.services.external_apis import AdzunaClient
from backend.services.redis import RedisCache
from backend.services.vertex_ai import VertexAIClient


logger = logging.getLogger(__name__)

async def run_job_hunter_workflow(*, user_id: str | None, query: str | None, limit: int = 50) -> dict[str, Any]:
    # Phase 2: Săn việc phù hợp theo match score.
    # Nếu thiếu cấu hình (AI/Adzuna/Redis) thì fallback mock để demo không bị kẹt.
    user_id = user_id or "demo-user"
    q = (query or "").strip() or "software engineer"

    # 1) Lấy jobs
    jobs: list[dict[str, Any]]
    try:
        jobs = AdzunaClient().search_jobs(query=q, limit=limit)
    except Exception:
        mock_path = Path(__file__).resolve().parents[1] / "mock_data" / "mock_jobs.json"
        jobs = json.loads(mock_path.read_text(encoding="utf-8"))

    # 2) Tính match score
    try:
        vertex = VertexAIClient()
        job_texts = [
            f"{j.get('title') or ''}\n{j.get('company') or ''}\n{j.get('description') or ''}".strip()
            for j in jobs
        ]
        job_vectors = vertex.embed_texts(job_texts)
        query_vector = vertex.embed_texts([q])[0]

        user = np.array(query_vector, dtype=np.float32)
        user_norm = np.linalg.norm(user) + 1e-12

        matches: list[dict[str, Any]] = []
        for j, vec in zip(jobs, job_vectors):
            v = np.array(vec, dtype=np.float32)
            denom = (np.linalg.norm(v) + 1e-12) * user_norm
            cosine = float(user.dot(v) / denom) if denom != 0 else 0.0
            match_score = max(0.0, min(100.0, (cosine + 1) / 2 * 100))
            if match_score >= 80:
                matches.append(
                    {
                        "job_id": str(j.get("job_id")),
                        "title": j.get("title"),
                        "company": j.get("company"),
                        "match_score": float(match_score),
                        "source": j.get("source"),
                    }
                )

        matches.sort(key=lambda x: x["match_score"], reverse=True)
        matches = matches[:limit]
    except Exception:
        logger.exception("Embed/score thất bại, fallback theo match_score có sẵn (mock)")
        matches = [j for j in jobs if float(j.get("match_score") or 0) >= 80]
        matches.sort(key=lambda x: float(x.get("match_score") or 0), reverse=True)
        matches = [
            {
                "job_id": str(j.get("job_id")),
                "title": j.get("title"),
                "company": j.get("company"),
                "match_score": float(j.get("match_score") or 0),
                "source": j.get("source"),
            }
            for j in matches[:limit]
        ]

    # 3) Cache Redis (nếu sẵn)
    try:
        cache = RedisCache()
        cache_key = f"job_search_{user_id}"
        cache.set_json(cache_key, matches, ttl_seconds=3600)
    except Exception:
        pass

    return {"status": "ok", "matches": matches, "meta": {"query": q, "count": len(matches)}}

