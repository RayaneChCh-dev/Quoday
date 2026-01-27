"""
Citation GraphQL schemas
"""
import strawberry
from typing import Optional
from datetime import datetime
from uuid import UUID
from .user_schema import UserType


@strawberry.type
class CitationType:
    """
    GraphQL type for Citation

    Règle métier:
    - Si user_id IS NULL → citation réelle (personnalité)
    - Si user_id IS NOT NULL → citation utilisateur
    """
    id: UUID
    msg: str
    created_at: datetime
    user_id: Optional[UUID]
    author_name: Optional[str]  # Pour les citations réelles
    author_avatar_url: Optional[str]  # Pour les citations réelles
    is_daily: bool

    # Relations
    user: Optional[UserType]  # None si citation réelle
    comments_count: int


@strawberry.input
class CreateCitationInput:
    """Input type for creating a citation"""
    msg: str
    # Pour les citations réelles (admin/système uniquement)
    author_name: Optional[str] = None
    author_avatar_url: Optional[str] = None
    is_daily: Optional[bool] = False
