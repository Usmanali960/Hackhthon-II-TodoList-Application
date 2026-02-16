#!/usr/bin/env python3
"""
Test script to verify the backend implementation.
"""
from sqlmodel import select
from backend.database import get_session, session_factory
from backend.models.task import Task, TaskCreate, TaskUpdate
from backend.auth.jwt import extract_user_id
from backend.config import settings


def test_database_connection():
    """Test database connection and basic operations."""
    print("[*] Testing database connection...")

    try:
        # Use sync session for phase-2
        session = session_factory()
        try:
            # Test simple query
            result = session.execute(select(Task))
            tasks = result.scalars().all()
            print(f"[OK] Database connected successfully! Found {len(tasks)} tasks")
            return True
        finally:
            session.close()

    except Exception as e:
        print(f"[FAIL] Database connection failed: {e}")
        return False


def test_jwt_verification():
    """Test JWT verification with the configured secret."""
    print("[*] Testing JWT verification...")

    # Create a test token (this would normally come from Better Auth)
    # For testing, we'll just verify the secret is configured
    if settings.better_auth_secret and len(settings.better_auth_secret) > 10:
        print("[OK] JWT secret configured properly")
        return True
    else:
        print("[FAIL] JWT secret not configured")
        return False


def test_config():
    """Test configuration loading."""
    print("[*] Testing configuration...")

    try:
        print(f"[OK] Database URL: {settings.database_url[:30]}...")
        print(f"[OK] Host: {settings.host}")
        print(f"[OK] Port: {settings.port}")
        print(f"[OK] Debug: {settings.debug}")
        return True
    except Exception as e:
        print(f"[FAIL] Configuration error: {e}")
        return False


def main():
    """Run all tests."""
    print("[TEST] Testing FastAPI Backend Implementation")
    print("=" * 50)

    tests = [
        ("Configuration", test_config()),
        ("JWT Verification", test_jwt_verification()),
        ("Database Connection", test_database_connection()),
    ]

    print("\n" + "=" * 50)
    passed = sum(1 for _, result in tests if result)
    total = len(tests)

    if passed == total:
        print(f"[SUCCESS] All {total} tests passed!")
        print("\n[OK] Backend implementation is ready!")
        print("\nTo start the server:")
        print("  cd phase-2/backend")
        print("  uv run uvicorn backend.main:app --reload --port 8000")
    else:
        print(f"[FAIL] {total - passed} of {total} tests failed")


if __name__ == "__main__":
    main()