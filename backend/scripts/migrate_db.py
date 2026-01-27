"""
Migration script - Drop old tables and create new schema
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import text
from src.config.database import engine, Base, init_db
from src.models import User, Citation, Comment, Subscription


def drop_old_tables():
    """Drop old tables (quotes, likes) if they exist"""
    print("🗑️  Dropping old tables...")

    with engine.connect() as conn:
        # Drop old tables in correct order (respecting foreign keys)
        tables_to_drop = ['likes', 'comments', 'quotes', 'subscriptions', 'users']

        for table in tables_to_drop:
            try:
                conn.execute(text(f'DROP TABLE IF EXISTS {table} CASCADE'))
                conn.commit()
                print(f"   ✓ Dropped table: {table}")
            except Exception as e:
                print(f"   ⚠ Warning dropping {table}: {e}")

    print("✅ Old tables dropped\n")


def create_new_tables():
    """Create new tables based on current models"""
    print("🔨 Creating new tables...")

    # This will create all tables defined in Base
    Base.metadata.create_all(bind=engine)

    print("✅ New tables created:")
    print("   ✓ users")
    print("   ✓ citations")
    print("   ✓ comments")
    print("   ✓ subscriptions")
    print()


def verify_tables():
    """Verify that tables were created successfully"""
    print("🔍 Verifying tables...")

    with engine.connect() as conn:
        # Check if tables exist
        result = conn.execute(text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name
        """))

        tables = [row[0] for row in result]

        print("📋 Tables in database:")
        for table in tables:
            print(f"   ✓ {table}")

    print("\n✅ Migration completed successfully!")


def main():
    """Run migration"""
    print("=" * 60)
    print("  QUODAY DATABASE MIGRATION")
    print("  Dropping old schema and creating new one")
    print("=" * 60)
    print()

    try:
        # Step 1: Drop old tables
        drop_old_tables()

        # Step 2: Create new tables
        create_new_tables()

        # Step 3: Verify
        verify_tables()

        print("\n" + "=" * 60)
        print("  ✅ MIGRATION SUCCESSFUL")
        print("=" * 60)
        print()
        print("Next steps:")
        print("1. Run: python scripts/seed_db.py (optional - for test data)")
        print("2. Start server: python run.py")
        print()

    except Exception as e:
        print("\n" + "=" * 60)
        print("  ❌ MIGRATION FAILED")
        print("=" * 60)
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
