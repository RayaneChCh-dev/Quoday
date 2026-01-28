"""
Google OAuth2 authentication
"""
from authlib.integrations.starlette_client import OAuth
from starlette.config import Config
from ..config.settings import get_settings

settings = get_settings()

# Initialize OAuth client
oauth = OAuth()

# Register Google OAuth provider
oauth.register(
    name='google',
    client_id=settings.GOOGLE_CLIENT_ID,
    client_secret=settings.GOOGLE_CLIENT_SECRET,
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={
        'scope': 'openid email profile',
        'redirect_uri': settings.GOOGLE_REDIRECT_URI
    }
)


async def get_google_user_info(token: dict) -> dict:
    """
    Récupère les informations de l'utilisateur Google depuis le token OAuth

    Args:
        token: Token OAuth2 retourné par Google

    Returns:
        dict avec email, name, picture, sub (Google user ID)
    """
    # Le token contient déjà les user info dans l'ID token
    return token.get('userinfo', {})
