"""
Authentication dependencies for GraphQL
"""
from typing import Optional
from uuid import UUID
from strawberry.types import Info
from sqlalchemy.orm import Session
from .jwt import verify_token
from ..models.user import User


def get_current_user(info: Info) -> Optional[User]:
    """
    Get current authenticated user from JWT token in request headers

    Args:
        info: Strawberry GraphQL Info object

    Returns:
        User object if authenticated, None otherwise
    """
    # Get token from Authorization header
    request = info.context["request"]
    auth_header = request.headers.get("Authorization")

    if not auth_header or not auth_header.startswith("Bearer "):
        return None

    token = auth_header.replace("Bearer ", "")
    user_id = verify_token(token)

    if not user_id:
        return None

    # Get database session
    db: Session = info.context["db"]

    # Fetch user from database
    user = db.query(User).filter(User.id == user_id).first()
    return user


def require_auth(info: Info) -> User:
    """
    Require authentication and return current user or raise error

    Args:
        info: Strawberry GraphQL Info object

    Returns:
        User object

    Raises:
        Exception if not authenticated
    """
    user = get_current_user(info)
    if not user:
        raise Exception("Authentication required")
    return user
