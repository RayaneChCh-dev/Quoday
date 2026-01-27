"""
Comment GraphQL schemas
"""
import strawberry
from typing import Optional
from datetime import datetime
from uuid import UUID
from .user_schema import UserType


@strawberry.type
class CommentType:
    """GraphQL type for Comment"""
    id: UUID
    user_id: UUID
    citation_id: UUID
    content: str
    created_at: datetime

    # Relationships
    user: Optional[UserType] = None


@strawberry.input
class CreateCommentInput:
    """Input type for creating a comment"""
    citation_id: UUID
    content: str
