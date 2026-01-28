"""
Authentication REST endpoints for OAuth
"""
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import RedirectResponse, JSONResponse
from sqlalchemy.orm import Session

from ..config.database import get_db
from ..models import User, Subscription
from ..auth.google_oauth import oauth
from ..auth.jwt import create_access_token
from ..auth.password import hash_password

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.get("/google/login")
async def google_login(request: Request):
    """
    Endpoint de démarrage du flux OAuth Google

    Redirige l'utilisateur vers la page de connexion Google
    """
    redirect_uri = request.url_for('google_callback')
    return await oauth.google.authorize_redirect(request, redirect_uri)


@router.get("/google/callback")
async def google_callback(request: Request):
    """
    Callback OAuth Google

    Récupère le token Google, extrait les infos utilisateur,
    crée ou récupère l'utilisateur, et retourne un JWT Quoday

    Returns:
        JSON avec token JWT et user data
    """
    try:
        # Récupérer le token OAuth depuis Google
        token = await oauth.google.authorize_access_token(request)

        # Extraire les informations utilisateur
        user_info = token.get('userinfo')
        if not user_info:
            raise HTTPException(status_code=400, detail="Failed to get user info from Google")

        email = user_info.get('email')
        name = user_info.get('name', '')
        picture = user_info.get('picture', '')
        google_id = user_info.get('sub')  # Google user ID unique

        if not email:
            raise HTTPException(status_code=400, detail="Email not provided by Google")

        # Connexion à la base de données
        db: Session = next(get_db())

        # Chercher l'utilisateur par email
        user = db.query(User).filter(User.email == email).first()

        if user:
            # Utilisateur existant → login
            pass
        else:
            # Nouvel utilisateur → créer le compte automatiquement
            # Générer un pseudo à partir du nom Google (ou email si pas de nom)
            base_pseudo = name.split()[0] if name else email.split('@')[0]

            # Vérifier l'unicité du pseudo
            pseudo = base_pseudo
            counter = 1
            while db.query(User).filter(User.pseudo == pseudo).first():
                pseudo = f"{base_pseudo}{counter}"
                counter += 1

            # Créer le nouvel utilisateur
            # Note: Le password_hash peut être vide ou un hash aléatoire pour les comptes OAuth
            user = User(
                pseudo=pseudo,
                email=email,
                password_hash=hash_password(google_id),  # Hash du Google ID comme password (non utilisé)
                avatar_url=picture
            )

            db.add(user)
            db.commit()
            db.refresh(user)

            # Créer la subscription par défaut (free)
            subscription = Subscription(
                user_id=user.id,
                plan="free"
            )
            db.add(subscription)
            db.commit()

        # Générer le JWT token Quoday (identique au login classique)
        jwt_token = create_access_token(user.id)

        # Retourner le token et les données utilisateur
        return JSONResponse({
            "token": jwt_token,
            "user": {
                "id": str(user.id),
                "pseudo": user.pseudo,
                "email": user.email,
                "avatar_url": user.avatar_url
            }
        })

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"OAuth authentication failed: {str(e)}")
