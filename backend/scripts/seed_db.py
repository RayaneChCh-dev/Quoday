"""
Seed database with sample data
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.config.database import SessionLocal
from src.models import User, Citation, Comment, Subscription
from src.auth import hash_password
import uuid


def seed_data():
    """Seed database with sample data"""
    db = SessionLocal()

    try:
        print("🌱 Seeding database...\n")

        # Create sample users
        print("👤 Creating sample users...")
        users = []

        user1 = User(
            pseudo="john_doe",
            email="john@example.com",
            password_hash=hash_password("password123"),
            avatar_url="https://i.pravatar.cc/150?img=1"
        )
        db.add(user1)
        users.append(user1)

        user2 = User(
            pseudo="jane_smith",
            email="jane@example.com",
            password_hash=hash_password("password123"),
            avatar_url="https://i.pravatar.cc/150?img=2"
        )
        db.add(user2)
        users.append(user2)

        user3 = User(
            pseudo="alice_wonder",
            email="alice@example.com",
            password_hash=hash_password("password123"),
            avatar_url="https://i.pravatar.cc/150?img=3"
        )
        db.add(user3)
        users.append(user3)

        db.commit()
        print(f"   ✓ Created {len(users)} users")

        # Create subscriptions for users
        print("💳 Creating subscriptions...")
        for i, user in enumerate(users):
            db.refresh(user)
            subscription = Subscription(
                user_id=user.id,
                plan="premium" if i == 0 else "free"
            )
            db.add(subscription)

        db.commit()
        print("   ✓ Created subscriptions")

        # Create real citations (from famous people)
        print("📝 Creating real citations...")
        real_citations = [
            {
                "msg": "La vie est ce qui se passe pendant que vous êtes occupé à faire d'autres plans.",
                "author_name": "John Lennon",
                "author_avatar_url": "https://i.pravatar.cc/150?img=10",
                "is_daily": True  # This is the daily quote
            },
            {
                "msg": "Soyez le changement que vous voulez voir dans le monde.",
                "author_name": "Gandhi",
                "author_avatar_url": "https://i.pravatar.cc/150?img=11",
                "is_daily": False
            },
            {
                "msg": "Le succès, c'est d'aller d'échec en échec sans perdre son enthousiasme.",
                "author_name": "Winston Churchill",
                "author_avatar_url": "https://i.pravatar.cc/150?img=12",
                "is_daily": False
            },
            {
                "msg": "La seule façon de faire du bon travail est d'aimer ce que vous faites.",
                "author_name": "Steve Jobs",
                "author_avatar_url": "https://i.pravatar.cc/150?img=13",
                "is_daily": False
            }
        ]

        for cit_data in real_citations:
            citation = Citation(
                msg=cit_data["msg"],
                user_id=None,  # NULL = citation réelle
                author_name=cit_data["author_name"],
                author_avatar_url=cit_data["author_avatar_url"],
                is_daily=cit_data["is_daily"]
            )
            db.add(citation)

        db.commit()
        print(f"   ✓ Created {len(real_citations)} real citations")

        # Create user citations
        print("💬 Creating user citations...")
        user_citations = [
            {
                "msg": "Le café, c'est la vie. Sans café, pas de code.",
                "user": user1
            },
            {
                "msg": "Debug aujourd'hui, déploie demain... ou pas.",
                "user": user2
            },
            {
                "msg": "La perfection est atteinte non pas quand il n'y a plus rien à ajouter, mais quand il n'y a plus rien à retirer.",
                "user": user3
            },
            {
                "msg": "Un bug en production vaut mieux que dix en développement... Ah non, attendez.",
                "user": user1
            },
            {
                "msg": "Le code fonctionne, ne touche à rien. JAMAIS.",
                "user": user2
            }
        ]

        created_user_citations = []
        for cit_data in user_citations:
            citation = Citation(
                msg=cit_data["msg"],
                user_id=cit_data["user"].id,
                author_name=None,  # NULL car c'est une citation utilisateur
                author_avatar_url=None,
                is_daily=False
            )
            db.add(citation)
            created_user_citations.append(citation)

        db.commit()
        print(f"   ✓ Created {len(user_citations)} user citations")

        # Create comments
        print("💭 Creating comments...")
        comments_count = 0

        # Refresh citations to get their IDs
        all_citations = db.query(Citation).all()

        for citation in all_citations[:4]:  # Add comments to first 4 citations
            # Comment from user2
            comment1 = Comment(
                user_id=users[1].id,
                citation_id=citation.id,
                content="J'adore cette citation ! 💯"
            )
            db.add(comment1)
            comments_count += 1

            # Comment from user3
            comment2 = Comment(
                user_id=users[2].id,
                citation_id=citation.id,
                content="Tellement vrai ! 🔥"
            )
            db.add(comment2)
            comments_count += 1

        db.commit()
        print(f"   ✓ Created {comments_count} comments")

        print("\n" + "=" * 60)
        print("  ✅ SEEDING SUCCESSFUL")
        print("=" * 60)
        print()
        print("📊 Summary:")
        print(f"   • {len(users)} users created")
        print(f"   • {len(real_citations)} real citations")
        print(f"   • {len(user_citations)} user citations")
        print(f"   • {comments_count} comments")
        print()
        print("🔑 Test credentials:")
        print("   Email: john@example.com")
        print("   Password: password123")
        print()

    except Exception as e:
        db.rollback()
        print(f"\n❌ Error seeding database: {e}")
        import traceback
        traceback.print_exc()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
