#!/usr/bin/env python3
"""
Database initialization script.
Creates all tables in the Neon PostgreSQL database.
"""
from sqlmodel import SQLModel
from backend.models.task import Task
from backend.database import engine
from backend.config import settings


def init_database():
    """Initialize database tables."""
    print("[*] Initializing database tables...")

    try:
        # Create all tables using the configured engine
        print("[*] Creating tables...")
        SQLModel.metadata.create_all(engine)

        print("[OK] Database initialized successfully!")
        print("[OK] Tables created: task")

        engine.dispose()

    except Exception as e:
        print(f"[FAIL] Error initializing database: {e}")
        raise


if __name__ == "__main__":
    init_database()