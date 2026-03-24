from __future__ import annotations

import logging
from typing import List

import vertexai

from backend.config import get_settings
from backend.utils.retry import default_retry

logger = logging.getLogger(__name__)


class VertexAIClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    @default_retry()
    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        # Phase 2: Embedding job/CV để so khớp bằng pgvector.
        if not self.settings.GCP_PROJECT_ID:
            raise RuntimeError("Chưa cấu hình GCP_PROJECT_ID để gọi Vertex AI")
        vertexai.init(project=self.settings.GCP_PROJECT_ID, location=self.settings.VERTEX_AI_LOCATION)

        from vertexai.language_models import TextEmbeddingModel

        model = TextEmbeddingModel.from_pretrained(self.settings.EMBEDDING_MODEL)
        # text-embedding-005 cho output dimension 768; SDK trả vector float.
        embeddings = []
        # API nhận list inputs; để tránh lỗi batch quá lớn, embed theo batch nhỏ.
        batch_size = 20
        for i in range(0, len(texts), batch_size):
            chunk = texts[i : i + batch_size]
            vectors = model.get_embeddings(chunk, task_type="RETRIEVAL_DOCUMENT")
            for v in vectors:
                embeddings.append(list(v.values))
        return embeddings

    @default_retry()
    def generate_text(self, prompt: str, *, model: str) -> str:
        if not self.settings.GCP_PROJECT_ID:
            raise RuntimeError("Chưa cấu hình GCP_PROJECT_ID để gọi Vertex AI")
        vertexai.init(project=self.settings.GCP_PROJECT_ID, location=self.settings.VERTEX_AI_LOCATION)
        from vertexai.generative_models import GenerativeModel

        gen_model = GenerativeModel(model)
        response = gen_model.generate_content(prompt)
        return getattr(response, "text", "") or str(response)

