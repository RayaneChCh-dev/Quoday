"""
GraphQL Query resolvers
"""
import strawberry
from typing import List, Optional
from uuid import UUID
from strawberry.types import Info
from sqlalchemy.orm import Session
from ..schemas import UserType, CitationType, CommentType
from ..models import User, Citation, Comment
from ..auth.dependencies import get_current_user


@strawberry.type
class Query:
    """GraphQL Query type with all query resolvers"""

    @strawberry.field
    def daily_quote(self, info: Info) -> Optional[CitationType]:
        """
        Get the daily quote (most recent citation marked as is_daily=True)

        Returns:
            CitationType or None if no daily quote exists
        """
        db: Session = info.context["db"]

        # Get the most recent daily citation
        citation = db.query(Citation).filter(
            Citation.is_daily == True
        ).order_by(Citation.created_at.desc()).first()

        if not citation:
            return None

        # Get comments count
        comments_count = db.query(Comment).filter(Comment.citation_id == citation.id).count()

        # Build user type if citation has user
        user_type = None
        if citation.user:
            user_type = UserType(
                id=citation.user.id,
                pseudo=citation.user.pseudo,
                email=citation.user.email,
                avatar_url=citation.user.avatar_url,
                created_at=citation.user.created_at
            )

        # Convert to GraphQL type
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

    @strawberry.field
    def quotes_feed(
        self,
        info: Info,
        limit: int = 20,
        offset: int = 0
    ) -> List[CitationType]:
        """
        Get feed of citations (paginated)

        Args:
            limit: Maximum number of citations to return (default: 20)
            offset: Number of citations to skip (default: 0)

        Returns:
            List of CitationType
        """
        db: Session = info.context["db"]

        # Get citations ordered by creation date (newest first)
        citations = db.query(Citation).order_by(
            Citation.created_at.desc()
        ).limit(limit).offset(offset).all()

        result = []
        for citation in citations:
            # Get comments count
            comments_count = db.query(Comment).filter(Comment.citation_id == citation.id).count()

            # Build user type if citation has user
            user_type = None
            if citation.user:
                user_type = UserType(
                    id=citation.user.id,
                    pseudo=citation.user.pseudo,
                    email=citation.user.email,
                    avatar_url=citation.user.avatar_url,
                    created_at=citation.user.created_at
                )

            result.append(CitationType(
                id=citation.id,
                msg=citation.msg,
                created_at=citation.created_at,
                user_id=citation.user_id,
                author_name=citation.author_name,
                author_avatar_url=citation.author_avatar_url,
                is_daily=citation.is_daily,
                user=user_type,
                comments_count=comments_count
            ))

        return result

    @strawberry.field
    def user(self, info: Info, user_id: UUID) -> Optional[UserType]:
        """
        Get user by ID

        Args:
            user_id: User UUID

        Returns:
            UserType or None if user not found
        """
        db: Session = info.context["db"]
        user = db.query(User).filter(User.id == user_id).first()

        if not user:
            return None

        return UserType(
            id=user.id,
            pseudo=user.pseudo,
            email=user.email,
            avatar_url=user.avatar_url,
            created_at=user.created_at
        )

    @strawberry.field
    def comments(self, info: Info, citation_id: UUID) -> List[CommentType]:
        """
        Get comments for a specific citation

        Args:
            citation_id: Citation UUID

        Returns:
            List of CommentType
        """
        db: Session = info.context["db"]

        comments = db.query(Comment).filter(
            Comment.citation_id == citation_id
        ).order_by(Comment.created_at.desc()).all()

        result = []
        for comment in comments:
            user_type = None
            if comment.user:
                user_type = UserType(
                    id=comment.user.id,
                    pseudo=comment.user.pseudo,
                    email=comment.user.email,
                    avatar_url=comment.user.avatar_url,
                    created_at=comment.user.created_at
                )

            result.append(CommentType(
                id=comment.id,
                user_id=comment.user_id,
                citation_id=comment.citation_id,
                content=comment.content,
                created_at=comment.created_at,
                user=user_type
            ))

        return result

    @strawberry.field
    def me(self, info: Info) -> Optional[UserType]:
        """
        Get current authenticated user

        Returns:
            UserType or None if not authenticated
        """
        user = get_current_user(info)
        if not user:
            return None

        return UserType(
            id=user.id,
            pseudo=user.pseudo,
            email=user.email,
            avatar_url=user.avatar_url,
            created_at=user.created_at
        )
