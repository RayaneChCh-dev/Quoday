"""
JWT token utilities
"""
from datetime import datetime, timedelta
from typing import Optional
import jwt
from uuid import UUID
from ..config.settings import get_settings

settings = get_settings()


def create_access_token(user_id: UUID) -> str:
    """
    Create a JWT access token for a user

    Args:
        user_id: User UUID

    Returns:
        JWT token string
    """
    expire = datetime.utcnow() + timedelta(days=settings.JWT_EXPIRATION_DAYS)
    payload = {
        "sub": str(user_id),
        "exp": expire,
        "iat": datetime.utcnow(),
    }
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)
    return token


def verify_token(token: str) -> Optional[UUID]:
    """
    Verify JWT token and extract user ID

    Args:
        token: JWT token string

    Returns:
        User UUID if valid, None otherwise
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[settings.JWT_ALGORITHM]
        )
        user_id_str: str = payload.get("sub")
        if user_id_str is None:
            return None
        return UUID(user_id_str)
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None
    except ValueError:
        return None
