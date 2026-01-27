"""
Generate a secure JWT secret for production use
"""
import secrets

def generate_secret(length=32):
    """Generate a secure random string for JWT secret"""
    return secrets.token_urlsafe(length)


if __name__ == "__main__":
    secret = generate_secret()
    print("Generated JWT Secret:")
    print("-" * 60)
    print(secret)
    print("-" * 60)
    print("\nAdd this to your .env file:")
    print(f"JWT_SECRET={secret}")
