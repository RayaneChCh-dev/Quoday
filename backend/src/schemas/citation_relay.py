"""
Citation Relay types - Pagination Relay pour le feed de citations

Implémente la spécification Relay pour permettre le scroll infini
avec cursors (first, after, last, before)
"""
import strawberry
from typing import Optional
from datetime import datetime
from uuid import UUID
from strawberry import relay
from .user_schema import UserType


@strawberry.type
class CitationNode(relay.Node):
    """
    Citation Node Relay - Implémente l'interface Node pour Relay

    Règle métier:
    - Si user_id IS NULL → citation réelle (personnalité)
    - Si user_id IS NOT NULL → citation utilisateur
    """
    id: relay.NodeID[UUID]  # ID global Relay
    msg: str
    created_at: datetime
    user_id: Optional[UUID]
    author_name: Optional[str]
    author_avatar_url: Optional[str]
    is_daily: bool

    # Relations
    user: Optional[UserType]
    comments_count: int

    @classmethod
    def resolve_id(cls, root) -> UUID:
        """
        Résout l'ID du node depuis le model SQLAlchemy
        Utilisé par Relay pour encoder/décoder les cursors
        """
        return root.id


@strawberry.type
class CitationEdge(relay.Edge[CitationNode]):
    """
    Citation Edge Relay - Représente un edge dans la connection

    Contient:
    - node: Le CitationNode
    - cursor: Le cursor pour la pagination
    """
    pass


@strawberry.type
class CitationConnection(relay.Connection[CitationNode]):
    """
    Citation Connection Relay - Connection paginée de citations

    Permet la pagination avec:
    - first/after: Pagination forward
    - last/before: Pagination backward

    Exemple de requête:
    ```graphql
    query {
      quotesFeed(first: 10) {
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
    pass
