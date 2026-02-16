"""
Test database connection with asyncpg
"""
import asyncio
from backend.database_async import async_engine as engine

async def test_connection():
    try:
        print("Testing database connection...")
        async with engine.begin() as conn:
            print("✅ Database connection successful!")
            result = await conn.execute("SELECT 1 as test")
            print(f"✅ Query executed successfully: {result}")
        print("✅ All database tests passed!")
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(test_connection())
