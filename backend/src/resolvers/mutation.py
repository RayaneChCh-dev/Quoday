"""
GraphQL Mutation resolvers
"""
import strawberry
from typing import Optional
from uuid import UUID
from strawberry.types import Info
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from ..schemas import (
    UserType,
    RegisterInput,
    LoginInput,
    LoginResponse,
    CitationType,
    CreateCitationInput,
    CommentType,
    CreateCommentInput
)
from ..models import User, Citation, Comment, Subscription
from ..auth import hash_password, verify_password, create_access_token
from ..auth.dependencies import require_auth


@strawberry.type
class Mutation:
    """GraphQL Mutation type with all mutation resolvers"""

    @strawberry.mutation
    def register(self, info: Info, input: RegisterInput) -> LoginResponse:
        """
        Register a new user

        Args:
            input: RegisterInput with pseudo, email, password, and optional avatar_url

        Returns:
            LoginResponse with token and user data

        Raises:
            Exception if pseudo or email already exists
        """
        db: Session = info.context["db"]

        # Check if user already exists
        existing_user = db.query(User).filter(
            (User.email == input.email) | (User.pseudo == input.pseudo)
        ).first()

        if existing_user:
            if existing_user.email == input.email:
                raise Exception("Email already registered")
            else:
                raise Exception("Pseudo already taken")

        # Create new user
        hashed_password = hash_password(input.password)
        new_user = User(
            pseudo=input.pseudo,
            email=input.email,
            password_hash=hashed_password,
            avatar_url=input.avatar_url
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        # Create default subscription (free)
        subscription = Subscription(
            user_id=new_user.id,
            plan="free"
        )
        db.add(subscription)
        db.commit()

        # Generate JWT token
        token = create_access_token(new_user.id)

        return LoginResponse(
            token=token,
            user=UserType(
                id=new_user.id,
                pseudo=new_user.pseudo,
                email=new_user.email,
                avatar_url=new_user.avatar_url,
                created_at=new_user.created_at
            )
        )

    @strawberry.mutation
    def login(self, info: Info, input: LoginInput) -> LoginResponse:
        """
        Login user with email and password

        Args:
            input: LoginInput with email and password

        Returns:
            LoginResponse with token and user data

        Raises:
            Exception if credentials are invalid
        """
        db: Session = info.context["db"]

        # Find user by email
        user = db.query(User).filter(User.email == input.email).first()

        if not user or not verify_password(input.password, user.password_hash):
            raise Exception("Invalid email or password")

        # Generate JWT token
        token = create_access_token(user.id)

        return LoginResponse(
            token=token,
            user=UserType(
                id=user.id,
                pseudo=user.pseudo,
                email=user.email,
                avatar_url=user.avatar_url,
                created_at=user.created_at
            )
        )

    @strawberry.mutation
    def create_citation(self, info: Info, input: CreateCitationInput) -> CitationType:
        """
        Create a new citation

        Règle métier:
        - Si l'utilisateur est authentifié → citation utilisateur (user_id rempli)
        - Si author_name fourni → citation réelle (user_id NULL)

        Args:
            input: CreateCitationInput with msg and optional author info

        Returns:
            CitationType of created citation

        Raises:
            Exception if not authenticated and no author_name provided
        """
        db: Session = info.context["db"]

        # Check authentication
        current_user = None
        try:
            current_user = require_auth(info)
        except:
            # Not authenticated - must provide author_name for real citation
            if not input.author_name:
                raise Exception("Authentication required or author_name must be provided")

        # Create citation
        new_citation = Citation(
            msg=input.msg,
            user_id=current_user.id if current_user else None,
            author_name=input.author_name,
            author_avatar_url=input.author_avatar_url,
            is_daily=input.is_daily or False
        )

        db.add(new_citation)
        db.commit()
        db.refresh(new_citation)

        # Build user type if applicable
        user_type = None
        if new_citation.user:
            user_type = UserType(
                id=current_user.id,
                pseudo=current_user.pseudo,
                email=current_user.email,
                avatar_url=current_user.avatar_url,
                created_at=current_user.created_at
            )

        return CitationType(
            id=new_citation.id,
            msg=new_citation.msg,
            created_at=new_citation.created_at,
            user_id=new_citation.user_id,
            author_name=new_citation.author_name,
            author_avatar_url=new_citation.author_avatar_url,
            is_daily=new_citation.is_daily,
            user=user_type,
            comments_count=0
        )

    @strawberry.mutation
    def comment_citation(self, info: Info, input: CreateCommentInput) -> CommentType:
        """
        Comment on a citation (requires authentication)

        Args:
            input: CreateCommentInput with citation_id and content

        Returns:
            CommentType of created comment

        Raises:
            Exception if not authenticated or citation not found
        """
        db: Session = info.context["db"]
        current_user = require_auth(info)

        # Check if citation exists
        citation = db.query(Citation).filter(Citation.id == input.citation_id).first()
        if not citation:
            raise Exception("Citation not found")

        # Create new comment
        new_comment = Comment(
            user_id=current_user.id,
            citation_id=input.citation_id,
            content=input.content
        )

        db.add(new_comment)
        db.commit()
        db.refresh(new_comment)

        return CommentType(
            id=new_comment.id,
            user_id=new_comment.user_id,
            citation_id=new_comment.citation_id,
            content=new_comment.content,
            created_at=new_comment.created_at,
            user=UserType(
                id=current_user.id,
                pseudo=current_user.pseudo,
                email=current_user.email,
                avatar_url=current_user.avatar_url,
                created_at=current_user.created_at
            )
        )

    @strawberry.mutation
    def set_daily_citation(self, info: Info, citation_id: UUID) -> CitationType:
        """
        Set a citation as daily quote (requires authentication)
        Removes is_daily from all other citations and sets it on the specified one

        Args:
            citation_id: UUID of citation to set as daily

        Returns:
            CitationType of updated citation

        Raises:
            Exception if not authenticated or citation not found
        """
        db: Session = info.context["db"]
        current_user = require_auth(info)

        # Check if citation exists
        citation = db.query(Citation).filter(Citation.id == citation_id).first()
        if not citation:
            raise Exception("Citation not found")

        # Remove is_daily from all citations
        db.query(Citation).update({"is_daily": False})

        # Set this citation as daily
        citation.is_daily = True
        db.commit()
        db.refresh(citation)

        # Get comments count
        comments_count = db.query(Comment).filter(Comment.citation_id == citation.id).count()

        # Build user type if applicable
        user_type = None
        if citation.user:
            user_type = UserType(
                id=citation.user.id,
                pseudo=citation.user.pseudo,
                email=citation.user.email,
                avatar_url=citation.user.avatar_url,
                created_at=citation.user.created_at
            )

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

