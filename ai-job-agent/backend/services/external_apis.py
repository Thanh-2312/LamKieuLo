from __future__ import annotations

import logging
from typing import Any

import requests

logger = logging.getLogger(__name__)


class AdzunaClient:
    def search_jobs(self, *, query: str, limit: int = 50) -> list[dict[str, Any]]:
        from backend.config import get_settings
        from backend.utils.retry import default_retry

        settings = get_settings()
        if not settings.ADZUNA_APP_ID or not settings.ADZUNA_APP_KEY:
            raise RuntimeError("Chưa cấu hình ADZUNA_APP_ID/ADZUNA_APP_KEY")

        url = f"https://api.adzuna.com/v1/api/jobs/us/search/{query}"
        params = {
            "app_id": settings.ADZUNA_APP_ID,
            "app_key": settings.ADZUNA_APP_KEY,
            "results_per_page": limit,
        }

        @default_retry()
        def _call() -> Any:
            res = requests.get(url, params=params, timeout=20)
            res.raise_for_status()
            return res.json()

        payload = _call()
        results = payload.get("results") or []
        mapped: list[dict[str, Any]] = []
        for item in results[:limit]:
            mapped.append(
                {
                    "job_id": str(item.get("id")),
                    "title": item.get("title"),
                    "company": (item.get("company") or {}).get("display_name")
                    if isinstance(item.get("company"), dict)
                    else item.get("company"),
                    "description": item.get("description") or "",
                    "source": "adzuna",
                }
            )
        return mapped


class GmailClient:
    def create_draft(self, *, to: str, subject: str, body: str) -> str:
        raise NotImplementedError("Gmail integration chưa được triển khai ở Phase 1")


class CalendarClient:
    def check_availability(self, *, start_iso: str, end_iso: str) -> bool:
        raise NotImplementedError("Calendar integration chưa được triển khai ở Phase 1")

    def create_event(self, *, start_iso: str, end_iso: str, title: str, description: str) -> str:
        raise NotImplementedError("Calendar integration chưa được triển khai ở Phase 1")

