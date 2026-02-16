"""
Database connection module for Neon PostgreSQL.
Uses SQLModel with psycopg2 for synchronous operations (Windows-compatible).
"""
import sqlalchemy
from sqlmodel import SQLModel, create_engine, Session
from backend.config import settings


# Create sync engine with psycopg2 (Windows-compatible)
db_url = settings.database_url

# Ensure SSL is enabled for Neon
if "?" not in db_url:
    db_url = f"{db_url}?sslmode=require"
elif "sslmode" not in db_url:
    db_url = f"{db_url}&sslmode=require"

# Use Neon's connection pooler by adding -pooler to hostname
if "-pooler" not in db_url and ".neon.tech" in db_url:
    import re
    db_url = re.sub(r'(ep-[^.]+)(\.)', r'\1-pooler\2', db_url)

# Create synchronous engine (no greenlet issues on Windows)
engine = create_engine(
    db_url,
    echo=False,  # Disable SQL query logging
    pool_pre_ping=True,
    pool_recycle=300,  # Recycle connections every 5 minutes
)


def get_session():
    """
    Dependency for FastAPI routes to get database session.
    Yields Session and closes it after use.
    """
    with Session(engine) as session:
        try:
            yield session
        finally:
            session.close()


def session_factory():
    """
    Factory function that returns a session context manager.
    Used by ChatKit store for database operations.
    """
    return Session(engine)


def init_db():
    """
    Initialize database - tables already exist in Neon PostgreSQL.
    Connection will be verified on first request.
    """
    print("[OK] Database engine initialized (connection will be verified on first request)")


def close_db():
    """
    Close database connections.
    Call this on application shutdown.
    """
    engine.dispose()
