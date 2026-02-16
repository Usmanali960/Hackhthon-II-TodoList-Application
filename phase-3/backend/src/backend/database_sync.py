"""
Synchronous database connection module for Neon PostgreSQL - Windows compatibility fix.
Uses psycopg2 with sync operations to avoid greenlet DLL issues on Windows + Python 3.13.
"""
from sqlmodel import SQLModel, create_engine, Session
from backend.config import settings


# Create sync engine for psycopg2
db_url = settings.database_url

# Ensure SSL is enabled for Neon
if "?" not in db_url:
    db_url = f"{db_url}?sslmode=require"
elif "sslmode" not in db_url:
    db_url = f"{db_url}&sslmode=require"

# Use Neon's connection pooler
if "-pooler" not in db_url and ".neon.tech" in db_url:
    import re
    db_url = re.sub(r'(ep-[^.]+)(\.)', r'\1-pooler\2', db_url)

# Create sync engine (no greenlet required)
engine = create_engine(
    db_url,
    echo=False,
    pool_pre_ping=True,
    pool_recycle=300,
)


def get_session():
    """
    Dependency for FastAPI routes to get database session (sync version).
    """
    with Session(engine) as session:
        yield session


def init_db():
    """
    Initialize database - create all tables (sync version).
    """
    SQLModel.metadata.create_all(engine)
    print("[OK] Database initialized")


def close_db():
    """
    Close database connections (sync version).
    """
    engine.dispose()
