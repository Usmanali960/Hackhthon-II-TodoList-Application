#!/usr/bin/env python3
"""
Database initialization script.
Creates all tables in the Neon PostgreSQL database.
"""
from sqlmodel import SQLModel, create_engine
from backend.models.task import Task
from backend.models.chatkit import ChatKitThread, ChatKitThreadItem
from backend.config import settings


def init_database():
    """Initialize database tables."""
    print("[*] Initializing database tables...")

    try:
        # Import all models to ensure they're registered with SQLModel
        from backend.models.task import Task
        from backend.models.chatkit import ChatKitThread, ChatKitThreadItem

        # Use sync engine for initialization (avoids greenlet issues on Windows)
        sync_url = settings.database_url.replace("postgresql+asyncpg://", "postgresql+psycopg2://")
        if "?" in sync_url:
            sync_url = sync_url.split("?")[0]

        sync_engine = create_engine(
            sync_url,
            echo=False,
            pool_pre_ping=True
        )

        # Create all tables
        print("[*] Creating tables...")
        SQLModel.metadata.create_all(sync_engine)

        print("[OK] Database initialized successfully!")
        print("[OK] Tables created: task, chatkit_thread, chatkit_thread_item")

        sync_engine.dispose()

    except Exception as e:
        print(f"[FAIL] Error initializing database: {e}")
        raise


if __name__ == "__main__":
    init_database()