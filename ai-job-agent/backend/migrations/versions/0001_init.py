from __future__ import annotations

from alembic import op

revision = "0001_init"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")

    op.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id UUID PRIMARY KEY,
            email VARCHAR(255) UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT NOW(),
            preferences JSONB NOT NULL DEFAULT '{}'::jsonb
        );
        """
    )

    op.execute(
        """
        CREATE TABLE IF NOT EXISTS cvs (
            id UUID PRIMARY KEY,
            user_id UUID REFERENCES users(id),
            file_url TEXT NOT NULL,
            vector_id TEXT,
            created_at TIMESTAMP DEFAULT NOW()
        );
        """
    )

    op.execute(
        """
        CREATE TABLE IF NOT EXISTS jobs (
            id UUID PRIMARY KEY,
            title VARCHAR(255),
            company VARCHAR(255),
            description TEXT,
            vector_id TEXT,
            source VARCHAR(100),
            created_at TIMESTAMP DEFAULT NOW()
        );
        """
    )

    op.execute(
        """
        CREATE TABLE IF NOT EXISTS job_matches (
            id UUID PRIMARY KEY,
            user_id UUID REFERENCES users(id),
            job_id UUID REFERENCES jobs(id),
            match_score FLOAT,
            status VARCHAR(50),
            created_at TIMESTAMP DEFAULT NOW()
        );
        """
    )

    op.execute(
        """
        CREATE TABLE IF NOT EXISTS interview_sessions (
            id UUID PRIMARY KEY,
            user_id UUID REFERENCES users(id),
            job_id UUID REFERENCES jobs(id),
            questions JSONB,
            answers JSONB,
            scores JSONB,
            feedback TEXT,
            created_at TIMESTAMP DEFAULT NOW()
        );
        """
    )

    op.execute(
        """
        CREATE TABLE IF NOT EXISTS embeddings (
            id UUID PRIMARY KEY,
            entity_type VARCHAR(50),
            entity_id UUID,
            vector vector(768),
            created_at TIMESTAMP DEFAULT NOW()
        );
        """
    )

    op.execute(
        """
        CREATE INDEX IF NOT EXISTS idx_job_matches_user_score
        ON job_matches (user_id, match_score DESC);
        """
    )

    # pgvector index dùng cho similarity search
    op.execute(
        """
        CREATE INDEX IF NOT EXISTS embeddings_vector_ivfflat_idx
        ON embeddings
        USING ivfflat (vector vector_cosine_ops)
        WITH (lists = 100);
        """
    )


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS embeddings")
    op.execute("DROP TABLE IF EXISTS interview_sessions")
    op.execute("DROP TABLE IF EXISTS job_matches")
    op.execute("DROP TABLE IF EXISTS jobs")
    op.execute("DROP TABLE IF EXISTS cvs")
    op.execute("DROP TABLE IF EXISTS users")

