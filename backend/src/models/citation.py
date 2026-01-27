"""
Citation model - Modèle citation
"""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Boolean, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from ..config.database import Base


class Citation(Base):
    """
    Citation model

    Règle métier:
    - Si user_id IS NULL → citation réelle (personnalité connue ou citation du jour)
    - Si user_id IS NOT NULL → citation créée par un utilisateur
    """
    __tablename__ = "citations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    msg = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # user_id nullable → permet les citations réelles (personnalités) sans utilisateur
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)

    # Pour les citations réelles (personnalités)
    author_name = Column(String(255), nullable=True)
    author_avatar_url = Column(String(500), nullable=True)

    # Flag pour la citation du jour
    is_daily = Column(Boolean, default=False, nullable=False, index=True)

    # Relationships
    user = relationship("User", back_populates="citations", foreign_keys=[user_id])
    comments = relationship("Comment", back_populates="citation", cascade="all, delete-orphan")

    def __repr__(self):
        if self.user_id:
            return f"<Citation(id={self.id}, user_id={self.user_id}, is_daily={self.is_daily})>"
        else:
            return f"<Citation(id={self.id}, author_name={self.author_name}, is_daily={self.is_daily})>"
