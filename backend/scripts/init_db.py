"""
Database initialization script
Creates all tables and optionally seeds sample data
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.config.database import init_db, engine
from src.models import User, Quote, Like, Comment
from src.auth.password import hash_password
from sqlalchemy.orm import Session


def create_tables():
    """Create all database tables"""
    print("Creating database tables...")
    init_db()
    print("✅ Tables created successfully!")


def seed_sample_data():
    """Seed database with sample data for testing"""
    print("\nSeeding sample data...")

    db = Session(bind=engine)

    try:
        # Create sample user
        sample_user = User(
            username="johndoe",
            email="john@example.com",
            password_hash=hash_password("password123"),
            avatar_url="https://i.pravatar.cc/150?img=1"
        )
        db.add(sample_user)
        db.commit()
        db.refresh(sample_user)
        print(f"✅ Created sample user: {sample_user.username}")

        # Create sample quotes
        quotes_content = [
            "The only way to do great work is to love what you do.",
            "Life is what happens when you're busy making other plans.",
            "The future belongs to those who believe in the beauty of their dreams.",
            "It is during our darkest moments that we must focus to see the light.",
            "Be yourself; everyone else is already taken."
        ]

        for content in quotes_content:
            quote = Quote(
                author_id=sample_user.id,
                content=content,
                is_daily=False
            )
            db.add(quote)

        # Set first quote as daily quote
        daily_quote = Quote(
            author_id=sample_user.id,
            content="Success is not final, failure is not fatal: it is the courage to continue that counts.",
            is_daily=True
        )
        db.add(daily_quote)

        db.commit()
        print(f"✅ Created {len(quotes_content) + 1} sample quotes")

        print("\n✅ Sample data seeded successfully!")
        print("\nSample credentials:")
        print("Email: john@example.com")
        print("Password: password123")

    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Initialize Quoday database")
    parser.add_argument(
        "--seed",
        action="store_true",
        help="Seed database with sample data"
    )

    args = parser.parse_args()

    create_tables()

    if args.seed:
        seed_sample_data()

    print("\n🎉 Database initialization complete!")
