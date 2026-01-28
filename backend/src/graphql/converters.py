"""
Helpers de conversion SQLAlchemy models → Strawberry GraphQL types

Réduit la duplication de code dans les resolvers
"""
from typing import Optional
from sqlalchemy.orm import Session
from strawberry import relay
from ..models import User, Citation, Comment
from ..schemas import UserType, CitationType, CommentType, CitationNode


def to_user_type(user: Optional[User]) -> Optional[UserType]:
    """
    Convertit un model User SQLAlchemy en UserType GraphQL

    Args:
        user: User model ou None

    Returns:
        UserType ou None
    """
    if not user:
        return None

    return UserType(
        id=user.id,
        pseudo=user.pseudo,
        email=user.email,
        avatar_url=user.avatar_url,
        created_at=user.created_at
    )


def to_citation_type(citation: Citation, db: Session) -> CitationType:
    """
    Convertit un model Citation SQLAlchemy en CitationType GraphQL

    Args:
        citation: Citation model
        db: SQLAlchemy session (pour calculer comments_count)

    Returns:
        CitationType
    """
    # Calculer le nombre de commentaires
    comments_count = db.query(Comment).filter(
        Comment.citation_id == citation.id
    ).count()

    # Convertir l'utilisateur associé (si présent)
    user_type = to_user_type(citation.user) if citation.user else None

    return CitationType(
        id=citation.id,
        msg=citation.msg,
        created_at=citation.created_at,
        user_id=citation.user_id,
        author_name=citation.author_name,
        author_avatar_url=citation.author_avatar_url,
        is_daily=citation.is_daily,
        user=user_type,
        comments_count=comments_count
    )


def to_comment_type(comment: Comment) -> CommentType:
    """
    Convertit un model Comment SQLAlchemy en CommentType GraphQL

    Args:
        comment: Comment model

    Returns:
        CommentType
    """
    # Convertir l'utilisateur associé
    user_type = to_user_type(comment.user) if comment.user else None

    return CommentType(
        id=comment.id,
        user_id=comment.user_id,
        citation_id=comment.citation_id,
        content=comment.content,
        created_at=comment.created_at,
        user=user_type
    )


def to_citation_node(citation: Citation, db: Session) -> CitationNode:
    """
    Convertit un model Citation SQLAlchemy en CitationNode Relay

    Utilisé pour la pagination Relay du feed de citations

    Args:
        citation: Citation model
        db: SQLAlchemy session (pour calculer comments_count)

    Returns:
        CitationNode
    """
    # Calculer le nombre de commentaires
    comments_count = db.query(Comment).filter(
        Comment.citation_id == citation.id
    ).count()

    # Convertir l'utilisateur associé (si présent)
    user_type = to_user_type(citation.user) if citation.user else None

    return CitationNode(
        id=citation.id,  # relay.NodeID gérera l'encoding automatiquement
        msg=citation.msg,
        created_at=citation.created_at,
        user_id=citation.user_id,
        author_name=citation.author_name,
        author_avatar_url=citation.author_avatar_url,
        is_daily=citation.is_daily,
        user=user_type,
        comments_count=comments_count
    )
