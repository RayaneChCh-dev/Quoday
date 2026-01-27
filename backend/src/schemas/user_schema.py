"""
User GraphQL schemas
"""
import strawberry
from typing import Optional
from datetime import datetime
from uuid import UUID


@strawberry.type
class UserType:
    """GraphQL type for User"""
    id: UUID
    pseudo: str
    email: str
    avatar_url: Optional[str]
    created_at: datetime


@strawberry.input
class RegisterInput:
    """Input type for user registration"""
    pseudo: str
    email: str
    password: str
    avatar_url: Optional[str] = None


@strawberry.input
class LoginInput:
    """Input type for user login"""
    email: str
    password: str


@strawberry.type
class LoginResponse:
    """Response type for login mutation"""
    token: str
    user: UserType
