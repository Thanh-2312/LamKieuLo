from __future__ import annotations

import logging
from typing import Any

from sqlalchemy import Engine, create_engine, text

from backend.config import get_settings

logger = logging.getLogger(__name__)


def get_engine() -> Engine:
    settings = get_settings()
    return create_engine(
        settings.alloydb_dsn,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
    )


class AlloyDBClient:
    def __init__(self) -> None:
        self._engine = get_engine()

    def healthcheck(self) -> bool:
        try:
            with self._engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            return True
        except Exception:
            logger.exception("AlloyDB healthcheck failed")
            return False

    def execute(self, query: str, params: dict[str, Any] | None = None) -> None:
        with self._engine.begin() as conn:
            conn.execute(text(query), params or {})

    def fetch_one(self, query: str, params: dict[str, Any] | None = None) -> Any:
        with self._engine.connect() as conn:
            return conn.execute(text(query), params or {}).fetchone()

