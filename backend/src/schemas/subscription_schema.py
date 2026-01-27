"""
Subscription GraphQL schemas
"""
import strawberry
from typing import Optional
from datetime import datetime
from uuid import UUID


@strawberry.type
class SubscriptionType:
    """GraphQL type for Subscription"""
    id: UUID
    user_id: UUID
    plan: str  # free or premium
    started_at: datetime
    ends_at: Optional[datetime]
