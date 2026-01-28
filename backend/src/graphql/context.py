"""
GraphQL Context - Middleware d'authentification GraphQL

Injecte automatiquement:
- request: FastAPI Request object
- db: SQLAlchemy Session
- current_user: User authentifié (ou None)
"""
from typing import Optional
from fastapi import Request, Depends
from sqlalchemy.orm import Session
from strawberry.fastapi import BaseContext
from ..auth.jwt import verify_token
from ..models.user import User
from ..config.database import get_db


class GraphQLContext(BaseContext):
    """
    Context GraphQL injecté dans tous les resolvers via info.context

    Attributes:
        request: FastAPI Request object
        db: SQLAlchemy database session
        current_user: Utilisateur authentifié (None si non authentifié)
    """
    def __init__(self, request: Request, db: Session, current_user: Optional[User] = None):
        super().__init__()
        self.request = request
        self.db = db
        self.current_user = current_user


async def get_graphql_context(
    request: Request,
    db: Session = Depends(get_db)
) -> GraphQLContext:
    """
    Context getter pour Strawberry GraphQL

    Décode automatiquement le JWT et injecte current_user dans le context.
    Si le token est invalide ou absent, current_user sera None.

    Args:
        request: FastAPI Request object
        db: SQLAlchemy database session (injected via Depends)

    Returns:
        GraphQLContext avec request, db, et current_user
    """
    # Session DB injectée via Depends

    # Extraire et vérifier le token JWT
    current_user: Optional[User] = None
    auth_header = request.headers.get("Authorization")

    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.replace("Bearer ", "")
        user_id = verify_token(token)

        if user_id:
            # Récupérer l'utilisateur depuis la DB
            current_user = db.query(User).filter(User.id == user_id).first()

    return GraphQLContext(
        request=request,
        db=db,
        current_user=current_user
    )


def require_auth(context: GraphQLContext) -> User:
    """
    Helper pour forcer l'authentification dans un resolver

    Usage dans un resolver:
        user = require_auth(info.context)

    Args:
        context: GraphQLContext

    Returns:
        User authentifié

    Raises:
        Exception: Si l'utilisateur n'est pas authentifié
    """
    if not context.current_user:
        raise Exception("Authentication required")
    return context.current_user
