"""
GraphQL Mutation resolvers - Version async avec context middleware
"""
import strawberry
from typing import Optional
from uuid import UUID
from strawberry.types import Info
import httpx
from ..schemas import (
    UserType,
    RegisterInput,
    LoginInput,
    LoginResponse,
    CitationType,
    CreateCitationInput,
    CommentType,
    CreateCommentInput,
    ReformulateInput,
    ReformulateResponse,
    GoogleAuthInput,
    SubscriptionType
)
from ..models import User, Citation, Comment, Subscription
from ..auth import hash_password, verify_password, create_access_token
from ..graphql import (
    GraphQLContext,
    require_auth,
    to_user_type,
    to_citation_type,
    to_comment_type
)


@strawberry.type
class Mutation:
    """GraphQL Mutation type - Tous les resolvers sont async"""

    @strawberry.mutation
    async def register(self, info: Info, input: RegisterInput) -> LoginResponse:
        """
        Inscription d'un nouvel utilisateur

        Logique métier:
        - Hash du password avec bcrypt
        - Création automatique d'une subscription "free"
        - Génération du JWT token

        Args:
            input: RegisterInput avec pseudo, email, password, et avatar_url optionnel

        Returns:
            LoginResponse avec token JWT et données utilisateur

        Raises:
            Exception: Si le pseudo ou l'email existe déjà
        """
        context: GraphQLContext = info.context
        db = context.db

        # Vérifier si l'utilisateur existe déjà
        existing_user = db.query(User).filter(
            (User.email == input.email) | (User.pseudo == input.pseudo)
        ).first()

        if existing_user:
            if existing_user.email == input.email:
                raise Exception("Email already registered")
            else:
                raise Exception("Pseudo already taken")

        # Créer le nouvel utilisateur avec password hashé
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

        # Créer la subscription par défaut (free)
        subscription = Subscription(
            user_id=new_user.id,
            plan="free"
        )
        db.add(subscription)
        db.commit()

        # Générer le JWT token
        token = create_access_token(new_user.id)

        return LoginResponse(
            token=token,
            user=to_user_type(new_user)
        )

    @strawberry.mutation
    async def login(self, info: Info, input: LoginInput) -> LoginResponse:
        """
        Connexion avec email et password

        Logique métier:
        - Vérification du password avec bcrypt
        - Génération du JWT token

        Args:
            input: LoginInput avec email et password

        Returns:
            LoginResponse avec token JWT et données utilisateur

        Raises:
            Exception: Si les credentials sont invalides
        """
        context: GraphQLContext = info.context
        db = context.db

        # Trouver l'utilisateur par email
        user = db.query(User).filter(User.email == input.email).first()

        if not user or not verify_password(input.password, user.password_hash):
            raise Exception("Invalid email or password")

        # Générer le JWT token
        token = create_access_token(user.id)

        return LoginResponse(
            token=token,
            user=to_user_type(user)
        )

    @strawberry.mutation
    async def login_with_google(self, info: Info, input: GoogleAuthInput) -> LoginResponse:
        """
        Connexion avec Google OAuth (GraphQL alternative)

        Alternative GraphQL au flow OAuth REST.
        Le frontend peut échanger le code d'autorisation Google contre un JWT Quoday.

        Logique métier:
        - Échange le code OAuth contre un token Google
        - Récupère les infos utilisateur depuis Google
        - Si l'email existe → login
        - Sinon → créer le compte automatiquement
        - Génération du JWT token Quoday

        Args:
            input: GoogleAuthInput avec le code d'autorisation Google

        Returns:
            LoginResponse avec token JWT et données utilisateur

        Raises:
            Exception: Si le code est invalide ou l'authentification échoue
        """
        from ..config.settings import get_settings

        context: GraphQLContext = info.context
        db = context.db
        settings = get_settings()

        try:
            # Échanger le code contre un token Google
            async with httpx.AsyncClient() as client:
                token_response = await client.post(
                    "https://oauth2.googleapis.com/token",
                    data={
                        "code": input.code,
                        "client_id": settings.GOOGLE_CLIENT_ID,
                        "client_secret": settings.GOOGLE_CLIENT_SECRET,
                        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
                        "grant_type": "authorization_code",
                    }
                )

                if token_response.status_code != 200:
                    raise Exception("Failed to exchange Google authorization code")

                token_data = token_response.json()
                access_token = token_data.get("access_token")

                # Récupérer les infos utilisateur depuis Google
                user_info_response = await client.get(
                    "https://www.googleapis.com/oauth2/v2/userinfo",
                    headers={"Authorization": f"Bearer {access_token}"}
                )

                if user_info_response.status_code != 200:
                    raise Exception("Failed to get user info from Google")

                user_info = user_info_response.json()

            email = user_info.get("email")
            name = user_info.get("name", "")
            picture = user_info.get("picture", "")
            google_id = user_info.get("id")

            if not email:
                raise Exception("Email not provided by Google")

            # Chercher l'utilisateur par email
            user = db.query(User).filter(User.email == email).first()

            if user:
                # Utilisateur existant → login
                pass
            else:
                # Nouvel utilisateur → créer le compte automatiquement
                base_pseudo = name.split()[0] if name else email.split("@")[0]

                # Vérifier l'unicité du pseudo
                pseudo = base_pseudo
                counter = 1
                while db.query(User).filter(User.pseudo == pseudo).first():
                    pseudo = f"{base_pseudo}{counter}"
                    counter += 1

                # Créer le nouvel utilisateur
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

            # Générer le JWT token Quoday
            token = create_access_token(user.id)

            return LoginResponse(
                token=token,
                user=to_user_type(user)
            )

        except Exception as e:
            raise Exception(f"Google OAuth authentication failed: {str(e)}")

    @strawberry.mutation
    async def create_citation(self, info: Info, input: CreateCitationInput) -> CitationType:
        """
        Créer une nouvelle citation

        Règle métier:
        - Si l'utilisateur est authentifié → citation utilisateur (user_id rempli)
        - Si author_name fourni sans auth → citation réelle (user_id NULL)

        Args:
            input: CreateCitationInput avec msg et infos author optionnelles

        Returns:
            CitationType de la citation créée

        Raises:
            Exception: Si non authentifié ET author_name non fourni
        """
        context: GraphQLContext = info.context
        db = context.db

        # Récupérer l'utilisateur authentifié (peut être None)
        current_user = context.current_user

        # Si pas authentifié, author_name doit être fourni pour une citation réelle
        if not current_user and not input.author_name:
            raise Exception("Authentication required or author_name must be provided")

        # Créer la citation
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

        # Convertir avec le helper
        return to_citation_type(new_citation, db)

    @strawberry.mutation
    async def comment_citation(self, info: Info, input: CreateCommentInput) -> CommentType:
        """
        Commenter une citation (authentification requise)

        Args:
            input: CreateCommentInput avec citation_id et content

        Returns:
            CommentType du commentaire créé

        Raises:
            Exception: Si non authentifié ou citation inexistante
        """
        context: GraphQLContext = info.context
        db = context.db

        # Vérifier l'authentification (lève une exception si non authentifié)
        current_user = require_auth(context)

        # Vérifier que la citation existe
        citation = db.query(Citation).filter(Citation.id == input.citation_id).first()
        if not citation:
            raise Exception("Citation not found")

        # Créer le nouveau commentaire
        new_comment = Comment(
            user_id=current_user.id,
            citation_id=input.citation_id,
            content=input.content
        )

        db.add(new_comment)
        db.commit()
        db.refresh(new_comment)

        # Convertir avec le helper
        return to_comment_type(new_comment)

    @strawberry.mutation
    async def set_daily_citation(self, info: Info, citation_id: UUID) -> CitationType:
        """
        Définir une citation comme citation du jour (authentification requise)

        Logique métier:
        - Enlève is_daily de toutes les autres citations
        - Définit is_daily=True sur la citation spécifiée

        Args:
            citation_id: UUID de la citation à marquer comme citation du jour

        Returns:
            CitationType de la citation mise à jour

        Raises:
            Exception: Si non authentifié ou citation inexistante
        """
        context: GraphQLContext = info.context
        db = context.db

        # Vérifier l'authentification (lève une exception si non authentifié)
        current_user = require_auth(context)

        # Vérifier que la citation existe
        citation = db.query(Citation).filter(Citation.id == citation_id).first()
        if not citation:
            raise Exception("Citation not found")

        # Enlever is_daily de toutes les citations
        db.query(Citation).update({"is_daily": False})

        # Définir cette citation comme citation du jour
        citation.is_daily = True
        db.commit()
        db.refresh(citation)

        # Convertir avec le helper
        return to_citation_type(citation, db)

    @strawberry.mutation
    async def update_citation(self, info: Info, citation_id: UUID, msg: str) -> CitationType:
        """
        Mettre à jour une citation (auteur uniquement)

        Seul l'auteur de la citation peut la modifier.

        Args:
            citation_id: UUID de la citation à modifier
            msg: Nouveau texte de la citation

        Returns:
            CitationType de la citation mise à jour

        Raises:
            Exception: Si non authentifié, citation inexistante, ou pas l'auteur
        """
        context: GraphQLContext = info.context
        db = context.db

        # Vérifier l'authentification
        current_user = require_auth(context)

        # Récupérer la citation
        citation = db.query(Citation).filter(Citation.id == citation_id).first()
        if not citation:
            raise Exception("Citation not found")

        # Vérifier que l'utilisateur est l'auteur
        if citation.user_id != current_user.id:
            raise Exception("You can only update your own citations")

        # Mettre à jour le message
        citation.msg = msg
        db.commit()
        db.refresh(citation)

        return to_citation_type(citation, db)

    @strawberry.mutation
    async def delete_citation(self, info: Info, citation_id: UUID) -> bool:
        """
        Supprimer une citation (auteur uniquement)

        Seul l'auteur de la citation peut la supprimer.
        Supprime aussi tous les commentaires associés (cascade).

        Args:
            citation_id: UUID de la citation à supprimer

        Returns:
            True si la suppression a réussi

        Raises:
            Exception: Si non authentifié, citation inexistante, ou pas l'auteur
        """
        context: GraphQLContext = info.context
        db = context.db

        # Vérifier l'authentification
        current_user = require_auth(context)

        # Récupérer la citation
        citation = db.query(Citation).filter(Citation.id == citation_id).first()
        if not citation:
            raise Exception("Citation not found")

        # Vérifier que l'utilisateur est l'auteur
        if citation.user_id != current_user.id:
            raise Exception("You can only delete your own citations")

        # Supprimer la citation (cascade supprime les commentaires)
        db.delete(citation)
        db.commit()

        return True

    @strawberry.mutation
    async def delete_comment(self, info: Info, comment_id: UUID) -> bool:
        """
        Supprimer un commentaire (auteur uniquement)

        Seul l'auteur du commentaire peut le supprimer.

        Args:
            comment_id: UUID du commentaire à supprimer

        Returns:
            True si la suppression a réussi

        Raises:
            Exception: Si non authentifié, commentaire inexistant, ou pas l'auteur
        """
        context: GraphQLContext = info.context
        db = context.db

        # Vérifier l'authentification
        current_user = require_auth(context)

        # Récupérer le commentaire
        comment = db.query(Comment).filter(Comment.id == comment_id).first()
        if not comment:
            raise Exception("Comment not found")

        # Vérifier que l'utilisateur est l'auteur
        if comment.user_id != current_user.id:
            raise Exception("You can only delete your own comments")

        # Supprimer le commentaire
        db.delete(comment)
        db.commit()

        return True

    @strawberry.mutation
    async def reformulate_citation(self, info: Info, input: ReformulateInput) -> ReformulateResponse:
        """
        Reformuler un texte avec un ton spécifique (IA simplifiée)

        Transforme un texte selon le ton demandé.
        MOCK pour l'instant (pas d'API IA réelle).

        Args:
            input: ReformulateInput avec text et tone

        Returns:
            ReformulateResponse avec le texte original et reformulé

        Tones disponibles:
        - humoristique: Ajoute de l'humour
        - sarcastique: Ton sarcastique
        - sérieux: Ton professionnel
        - poétique: Style poétique
        - calme: Ton apaisant
        - inspirant: Motivant et inspirant
        - philosophique: Réflexion profonde
        """
        original_text = input.text
        tone = input.tone.lower()

        # Mock de reformulation selon le ton
        reformulations = {
            "humoristique": f"😄 {original_text} (Oui, j'ai vraiment dit ça avec un sourire !)",
            "sarcastique": f"Oh génial... {original_text} Comme si c'était une révélation 🙄",
            "sérieux": f"De manière objective et réfléchie : {original_text}",
            "poétique": f"🌸 Sous le ciel étoilé, une vérité résonne : {original_text}",
            "calme": f"Respirez profondément... {original_text} ☮️",
            "inspirant": f"💪 Souvenez-vous : {original_text} Vous êtes capable de grandes choses !",
            "philosophique": f"🤔 Réfléchissons un instant... {original_text} Qu'est-ce que cela nous enseigne sur la condition humaine ?"
        }

        # Reformulation par défaut si le ton n'est pas reconnu
        reformulated = reformulations.get(tone, f"[{tone}] {original_text}")

        return ReformulateResponse(
            original_text=original_text,
            reformulated_text=reformulated,
            tone=tone
        )

    @strawberry.mutation
    async def upgrade_to_premium(self, info: Info) -> SubscriptionType:
        """
        Passer à l'abonnement premium (sans paiement pour MVP)

        Met à jour l'abonnement de l'utilisateur de "free" à "premium".
        Dans un système réel, cette mutation serait appelée après un paiement Stripe réussi.
        Pour le MVP, c'est un upgrade direct sans vérification de paiement.

        Returns:
            SubscriptionType avec plan="premium"

        Raises:
            Exception: Si non authentifié ou déjà premium
        """
        from datetime import datetime, timedelta

        context: GraphQLContext = info.context
        db = context.db

        # Vérifier l'authentification
        current_user = require_auth(context)

        # Récupérer l'abonnement de l'utilisateur
        subscription = db.query(Subscription).filter(
            Subscription.user_id == current_user.id
        ).first()

        if not subscription:
            raise Exception("No subscription found")

        if subscription.plan == "premium":
            raise Exception("Already subscribed to premium")

        # Upgrade vers premium
        subscription.plan = "premium"
        subscription.started_at = datetime.utcnow()
        # Pour le MVP, premium est illimité (ends_at = None)
        # Dans un vrai système, on pourrait définir: ends_at = datetime.utcnow() + timedelta(days=30)
        subscription.ends_at = None

        db.commit()
        db.refresh(subscription)

        return SubscriptionType(
            id=subscription.id,
            user_id=subscription.user_id,
            plan=subscription.plan,
            started_at=subscription.started_at,
            ends_at=subscription.ends_at
        )

    @strawberry.mutation
    async def downgrade_to_free(self, info: Info) -> SubscriptionType:
        """
        Repasser à l'abonnement gratuit

        Met à jour l'abonnement de l'utilisateur de "premium" à "free".
        Équivalent à une annulation d'abonnement.

        Returns:
            SubscriptionType avec plan="free"

        Raises:
            Exception: Si non authentifié ou déjà free
        """
        from datetime import datetime

        context: GraphQLContext = info.context
        db = context.db

        # Vérifier l'authentification
        current_user = require_auth(context)

        # Récupérer l'abonnement de l'utilisateur
        subscription = db.query(Subscription).filter(
            Subscription.user_id == current_user.id
        ).first()

        if not subscription:
            raise Exception("No subscription found")

        if subscription.plan == "free":
            raise Exception("Already on free plan")

        # Downgrade vers free
        subscription.plan = "free"
        subscription.started_at = datetime.utcnow()
        subscription.ends_at = None

        db.commit()
        db.refresh(subscription)

        return SubscriptionType(
            id=subscription.id,
            user_id=subscription.user_id,
            plan=subscription.plan,
            started_at=subscription.started_at,
            ends_at=subscription.ends_at
        )

