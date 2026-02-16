"""
Simple database connection test with psycopg2
"""
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

db_url = os.getenv("DATABASE_URL")
print(f"Connecting to database...")
print(f"URL (masked): {db_url[:30]}...{db_url[-30:]}")

try:
    # Simple connection test
    conn = psycopg2.connect(db_url, connect_timeout=10)
    print("SUCCESS: Database connected!")

    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    version = cursor.fetchone()
    print(f"PostgreSQL version: {version[0]}")

    cursor.close()
    conn.close()
    print("SUCCESS: All tests passed!")

except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
