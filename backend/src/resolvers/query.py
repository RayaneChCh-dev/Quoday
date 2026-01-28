"""
GraphQL Query resolvers - Version async avec context middleware
"""
import strawberry
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from strawberry.types import Info
from strawberry import relay
from ..schemas import UserType, CitationType, CommentType, CitationConnection, CitationNode, CitationEdge, SubscriptionType
from ..models import User, Citation, Comment, Subscription
from ..graphql import GraphQLContext, to_user_type, to_citation_type, to_comment_type, to_citation_node


@strawberry.type
class Query:
    """GraphQL Query type - Tous les resolvers sont async"""

    @strawberry.field
    async def daily_quote(self, info: Info) -> Optional[CitationType]:
        """
        Récupère la citation du jour (is_daily=True, la plus récente)

        Returns:
            CitationType ou None si aucune citation du jour n'existe
        """
        context: GraphQLContext = info.context
        db = context.db

        # Récupérer la citation du jour la plus récente
        citation = db.query(Citation).filter(
            Citation.is_daily == True
        ).order_by(Citation.created_at.desc()).first()

        if not citation:
            return None

        # Convertir avec le helper
        return to_citation_type(citation, db)

    @strawberry.field
    async def quotes_feed(
        self,
        info: Info,
        limit: int = 20,
        offset: int = 0
    ) -> List[CitationType]:
        """
        Feed paginé de citations (newest first) - Legacy pagination

        NOTE: Cette query est conservée pour rétrocompatibilité.
        Utilisez quotesFeedRelay pour la pagination Relay (scroll infini).

        Args:
            limit: Nombre maximum de citations à retourner (défaut: 20)
            offset: Nombre de citations à skip (défaut: 0)

        Returns:
            Liste de CitationType
        """
        context: GraphQLContext = info.context
        db = context.db

        # Récupérer les citations ordonnées par date (newest first)
        citations = db.query(Citation).order_by(
            Citation.created_at.desc()
        ).limit(limit).offset(offset).all()

        # Convertir toutes les citations avec le helper
        return [to_citation_type(citation, db) for citation in citations]

    @strawberry.field
    async def quotes_feed_relay(
        self,
        info: Info,
        first: Optional[int] = 20,
        after: Optional[str] = None,
    ) -> CitationConnection:
        """
        Feed paginé de citations avec pagination Relay (scroll infini)

        Pagination Relay basée sur des cursors timestamp pour le scroll infini.
        Optimisé pour la performance avec limite de query DB.

        Args:
            first: Nombre de citations à récupérer (défaut: 20)
            after: Cursor après lequel récupérer les citations

        Returns:
            CitationConnection avec edges, nodes, et pageInfo

        Exemple:
            ```graphql
            query {
              quotesFeedRelay(first: 10) {
                edges {
                  node {
                    id
                    msg
                    authorName
                  }
                  cursor
                }
                pageInfo {
                  hasNextPage
                  hasPreviousPage
                  startCursor
                  endCursor
                }
              }
            }
            ```
        """
        context: GraphQLContext = info.context
        db = context.db

        # Query de base: citations ordonnées par date (newest first)
        query = db.query(Citation).order_by(Citation.created_at.desc())

        # Si un cursor 'after' est fourni, filtrer les citations après ce timestamp
        if after:
            try:
                # Décoder le cursor (format: base64("Citation:timestamp"))
                decoded = relay.from_base64(after)
                # Le decoded contient "timestamp"
                cursor_dt = datetime.fromisoformat(decoded)
                # Filtrer les citations créées avant ce timestamp (car newest first)
                query = query.filter(Citation.created_at < cursor_dt)
            except Exception:
                # Si le cursor est invalide, ignorer
                pass

        # Récupérer first + 1 citations pour détecter hasNextPage
        citations = query.limit(first + 1).all()

        # Vérifier s'il y a une page suivante
        has_next_page = len(citations) > first
        if has_next_page:
            citations = citations[:first]  # Retirer la citation supplémentaire

        # Convertir les citations en CitationNode et créer les edges
        edges = []
        for citation in citations:
            node = to_citation_node(citation, db)
            # Créer un cursor basé sur le timestamp (plus simple et plus efficace)
            cursor = relay.to_base64("Citation", citation.created_at.isoformat())
            edges.append(CitationEdge(node=node, cursor=cursor))

        # PageInfo
        page_info = relay.PageInfo(
            has_next_page=has_next_page,
            has_previous_page=after is not None,
            start_cursor=edges[0].cursor if edges else None,
            end_cursor=edges[-1].cursor if edges else None,
        )

        return CitationConnection(edges=edges, page_info=page_info)

    @strawberry.field
    async def user(self, info: Info, user_id: UUID) -> Optional[UserType]:
        """
        Récupère un utilisateur par son ID

        Args:
            user_id: UUID de l'utilisateur

        Returns:
            UserType ou None si l'utilisateur n'existe pas
        """
        context: GraphQLContext = info.context
        db = context.db

        user = db.query(User).filter(User.id == user_id).first()
        return to_user_type(user)

    @strawberry.field
    async def comments(self, info: Info, citation_id: UUID) -> List[CommentType]:
        """
        Récupère les commentaires d'une citation spécifique

        Args:
            citation_id: UUID de la citation

        Returns:
            Liste de CommentType
        """
        context: GraphQLContext = info.context
        db = context.db

        comments = db.query(Comment).filter(
            Comment.citation_id == citation_id
        ).order_by(Comment.created_at.desc()).all()

        # Convertir tous les commentaires avec le helper
        return [to_comment_type(comment) for comment in comments]

    @strawberry.field
    async def me(self, info: Info) -> Optional[UserType]:
        """
        Récupère l'utilisateur authentifié courant

        Returns:
            UserType ou None si non authentifié
        """
        context: GraphQLContext = info.context

        # Le current_user est déjà injecté par le context middleware
        return to_user_type(context.current_user)

    @strawberry.field
    async def my_subscription(self, info: Info) -> Optional[SubscriptionType]:
        """
        Récupère l'abonnement de l'utilisateur authentifié

        Retourne le plan (free/premium) de l'utilisateur.

        Returns:
            SubscriptionType ou None si non authentifié

        Raises:
            Exception: Si l'utilisateur n'a pas d'abonnement
        """
        context: GraphQLContext = info.context
        db = context.db

        # Vérifier l'authentification
        if not context.current_user:
            return None

        # Récupérer l'abonnement de l'utilisateur
        subscription = db.query(Subscription).filter(
            Subscription.user_id == context.current_user.id
        ).first()

        if not subscription:
            # Si pas d'abonnement, créer un abonnement free par défaut
            subscription = Subscription(
                user_id=context.current_user.id,
                plan="free"
            )
            db.add(subscription)
            db.commit()
            db.refresh(subscription)

        return SubscriptionType(
            id=subscription.id,
            user_id=subscription.user_id,
            plan=subscription.plan,
            started_at=subscription.started_at,
            ends_at=subscription.ends_at
        )
