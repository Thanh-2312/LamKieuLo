from __future__ import annotations

import logging
import os
import uuid

from google.cloud import storage

from backend.config import get_settings
from backend.utils.retry import default_retry

logger = logging.getLogger(__name__)


class GCSClient:
    def __init__(self) -> None:
        self._settings = get_settings()
        self._client = storage.Client()
        self._bucket = self._settings.GCS_BUCKET_NAME

    @default_retry()
    def upload_bytes(self, *, content: bytes, content_type: str, object_prefix: str) -> str:
        if not self._bucket:
            raise RuntimeError("Chưa cấu hình GCS_BUCKET_NAME")
        ext = content_type.split("/")[-1] or "bin"
        object_name = f"{object_prefix}/{uuid.uuid4()}.{ext}"
        bucket = self._client.bucket(self._bucket)
        blob = bucket.blob(object_name)
        blob.upload_from_string(content, content_type=content_type)
        return f"gs://{self._bucket}/{object_name}"

    def get_public_url(self, *, gs_uri: str) -> str | None:
        # Phase 2 sẽ cấu hình signed URL khi cần; local fallback trả None.
        _ = gs_uri
        return None

