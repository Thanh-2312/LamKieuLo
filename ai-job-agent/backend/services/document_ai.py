from __future__ import annotations

import logging
from typing import Any

from google.cloud import documentai_v1 as documentai

from backend.config import get_settings
from backend.utils.retry import default_retry

logger = logging.getLogger(__name__)


class DocumentAIClient:
    def __init__(self) -> None:
        self._settings = get_settings()
        self._client = documentai.DocumentProcessorServiceClient()

    def _processor_name(self) -> str:
        if not self._settings.DOC_AI_PROJECT_ID or not self._settings.DOC_AI_LOCATION or not self._settings.DOC_AI_PROCESSOR_ID:
            raise RuntimeError("Chưa cấu hình Document AI (DOC_AI_PROJECT_ID/DOC_AI_LOCATION/DOC_AI_PROCESSOR_ID)")
        return self._client.processor_path(
            self._settings.DOC_AI_PROJECT_ID,
            self._settings.DOC_AI_LOCATION,
            self._settings.DOC_AI_PROCESSOR_ID,
        )

    @default_retry()
    def parse_pdf_to_text(self, *, pdf_bytes: bytes, mime_type: str = "application/pdf") -> dict[str, Any]:
        processor_name = self._processor_name()

        raw_document = documentai.RawDocument(content=pdf_bytes, mime_type=mime_type)
        request = documentai.ProcessRequest(name=processor_name, raw_document=raw_document)
        result = self._client.process_document(request=request)

        text = result.document.text or ""
        return {"text": text, "meta": {"document_ai_status": result.document.status.name}}

