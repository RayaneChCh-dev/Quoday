"""
Google OAuth GraphQL schemas
"""
import strawberry


@strawberry.input
class GoogleAuthInput:
    """Input type for Google OAuth authentication"""
    code: str  # Authorization code from Google OAuth flow
