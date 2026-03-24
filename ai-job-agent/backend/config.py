from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # GCP
    GCP_PROJECT_ID: str | None = None
    GCP_REGION: str = "us-central1"
    VERTEX_AI_LOCATION: str = "us-central1"

    # AI
    GEMINI_PRO_MODEL: str = "gemini-1.5-pro"
    GEMINI_FLASH_MODEL: str = "gemini-1.5-flash"
    EMBEDDING_MODEL: str = "text-embedding-005"

    # AlloyDB / Postgres + pgvector
    ALLOYDB_HOST: str | None = None
    ALLOYDB_PORT: int = 5432
    ALLOYDB_USER: str | None = None
    ALLOYDB_PASSWORD: str | None = None
    ALLOYDB_DATABASE: str = "postgres"
    ALLOYDB_SSLMODE: str = "disable"

    # Redis
    REDIS_HOST: str | None = None
    REDIS_PORT: int = 6379

    # Storage
    GCS_BUCKET_NAME: str | None = None

    # Document AI (optional - dùng nếu có)
    DOC_AI_PROJECT_ID: str | None = None
    DOC_AI_LOCATION: str | None = None
    DOC_AI_PROCESSOR_ID: str | None = None

    # External APIs
    ADZUNA_APP_ID: str | None = None
    ADZUNA_APP_KEY: str | None = None

    # Firebase (for FCM / hosting integration later)
    FIREBASE_API_KEY: str | None = None

    # Runtime
    LOG_LEVEL: str = "INFO"

    @property
    def alloydb_dsn(self) -> str:
        if not (self.ALLOYDB_HOST and self.ALLOYDB_USER and self.ALLOYDB_PASSWORD):
            raise RuntimeError("Chưa cấu hình AlloyDB (ALLOYDB_HOST/ALLOYDB_USER/ALLOYDB_PASSWORD)")
        sslmode = self.ALLOYDB_SSLMODE
        return (
            "postgresql+psycopg://"
            f"{self.ALLOYDB_USER}:{self.ALLOYDB_PASSWORD}@{self.ALLOYDB_HOST}:{self.ALLOYDB_PORT}/{self.ALLOYDB_DATABASE}"
            f"?sslmode={sslmode}"
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()

