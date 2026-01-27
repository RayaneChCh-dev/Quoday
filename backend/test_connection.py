"""
Script to test NeonDB connection
Run this to verify your database connection works
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load environment variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

print("🔍 Testing NeonDB Connection...")
print(f"📊 Database URL: {DATABASE_URL[:50]}...")

try:
    # Create engine
    engine = create_engine(DATABASE_URL)

    # Test connection
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        version = result.fetchone()[0]
        print("\n✅ Connection successful!")
        print(f"📌 PostgreSQL version: {version}")

        # Check if tables exist
        result = connection.execute(text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
        """))
        tables = [row[0] for row in result.fetchall()]

        if tables:
            print(f"\n📋 Existing tables: {', '.join(tables)}")
        else:
            print("\n⚠️  No tables found. Run 'python scripts/init_db.py' to create them.")

except Exception as e:
    print(f"\n❌ Connection failed: {e}")
    print("\n🔧 Troubleshooting:")
    print("1. Check your DATABASE_URL in .env")
    print("2. Verify NeonDB instance is active")
    print("3. Check your internet connection")
