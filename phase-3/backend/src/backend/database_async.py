"""
Async database connection module for Neon PostgreSQL with SQLAlchemy async support.
Uses async engine and async sessions for FastAPI compatibility.
"""
import sqlalchemy
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from backend.config import settings


# Create async engine with Neon PostgreSQL
db_url = settings.database_url

# Convert postgresql:// to postgresql+asyncpg:// for async driver
if db_url.startswith("postgresql://"):
    db_url = db_url.replace("postgresql://", "postgresql+asyncpg://", 1)

# Ensure SSL is enabled for Neon
if "?" not in db_url:
    db_url = f"{db_url}?sslmode=require"
elif "sslmode" not in db_url:
    db_url = f"{db_url}&sslmode=require"

# Use Neon's connection pooler by adding -pooler to hostname
if "-pooler" not in db_url and ".neon.tech" in db_url:
    import re
    db_url = re.sub(r'(ep-[^.]+)(\.)', r'\1-pooler\2', db_url)

# Create async engine
async_engine = create_async_engine(
    db_url,
    echo=False,  # Disable SQL query logging
    pool_pre_ping=True,
    pool_recycle=300,  # Recycle connections every 5 minutes
)

# Create async session maker
AsyncSessionFactory = sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)


async def get_async_session():
    """
    Dependency for FastAPI routes to get async database session.
    Yields AsyncSession and closes it after use.
    """
    async with AsyncSessionFactory() as session:
        try:
            yield session
        finally:
            await session.close()


async def init_db():
    """
    Initialize database - verify connection.
    Tables should already exist in Neon PostgreSQL.
    Call this on application startup.
    """
    try:
        # Just verify connection works
        async with async_engine.connect() as conn:
            await conn.execute(sqlalchemy.text("SELECT 1"))
        print("[OK] Database connection verified")
    except Exception as e:
        print(f"[ERROR] Database connection failed: {e}")
        raise


async def close_db():
    """
    Close database connections.
    Call this on application shutdown.
    """
    await async_engine.dispose()