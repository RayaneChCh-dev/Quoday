"""
Reformulation GraphQL schemas - IA simplifiée
"""
import strawberry
from typing import Optional


@strawberry.input
class ReformulateInput:
    """Input type for citation reformulation"""
    text: str
    tone: str  # humoristique, sarcastique, sérieux, poétique, calme, inspirant, philosophique


@strawberry.type
class ReformulateResponse:
    """Response type for citation reformulation"""
    original_text: str
    reformulated_text: str
    tone: str
