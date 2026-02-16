"""
Database connection module for Neon PostgreSQL.
Uses SQLModel with psycopg2 for synchronous operations (Windows-compatible).
"""
import sqlalchemy
from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.orm import sessionmaker
from backend.config import settings
import re


# Create sync engine for psycopg2
# Remove query parameters and convert to sync URL
db_url = settings.database_url.replace("postgresql://", "postgresql+psycopg2://")
if "?" in db_url:
    db_url = db_url.split("?")[0]

# Use Neon's connection pooler by adding -pooler to hostname
# This handles connection caching on Neon's side, avoiding InvalidCachedStatementError
if "-pooler" not in db_url and ".neon.tech" in db_url:
    # Add -pooler to the hostname: ep-xxx.region.neon.tech -> ep-xxx-pooler.region.neon.tech
    db_url = re.sub(r'(ep-[^.]+)(\.)', r'\1-pooler\2', db_url)

# Create sync engine
engine = create_engine(
    db_url,
    echo=settings.debug,
    pool_pre_ping=True,
    pool_recycle=300,  # Recycle connections every 5 minutes
)


# Create session factory
session_factory = sessionmaker(
    engine,
    expire_on_commit=False
)


def get_session():
    """
    Dependency for FastAPI routes to get database session.
    Yields Session and closes it after use.
    """
    session = session_factory()
    try:
        yield session
    finally:
        session.close()


def session_factory():
    """
    Factory function that returns a session context manager.
    Can be used directly: with session_factory() as session:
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