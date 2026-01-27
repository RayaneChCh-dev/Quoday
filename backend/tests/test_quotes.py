"""
Quote functionality tests
"""
import pytest


def test_create_quote_authenticated(client, auth_token):
    """Test creating a quote with authentication"""
    query = """
    mutation {
        createQuote(input: {
            content: "This is a test quote"
        }) {
            id
            content
            author {
                username
            }
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query},
        headers={"Authorization": f"Bearer {auth_token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert data["data"]["createQuote"]["content"] == "This is a test quote"


def test_create_quote_unauthenticated(client):
    """Test creating a quote without authentication fails"""
    query = """
    mutation {
        createQuote(input: {
            content: "This should fail"
        }) {
            id
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Authentication required" in str(data["errors"])


def test_get_quotes_feed(client, sample_quote):
    """Test getting quotes feed"""
    query = """
    query {
        quotes(limit: 10, offset: 0) {
            id
            content
            author {
                username
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert "quotes" in data["data"]
    assert len(data["data"]["quotes"]) > 0


def test_get_daily_quote(client, db_session, sample_user):
    """Test getting daily quote"""
    from src.models import Quote

    # Create a daily quote
    daily_quote = Quote(
        author_id=sample_user.id,
        content="Daily inspiration",
        is_daily=True
    )
    db_session.add(daily_quote)
    db_session.commit()

    query = """
    query {
        dailyQuote {
            id
            content
            isDaily
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert data["data"]["dailyQuote"]["content"] == "Daily inspiration"
    assert data["data"]["dailyQuote"]["isDaily"] is True


def test_quotes_pagination(client, db_session, sample_user):
    """Test quotes feed pagination"""
    from src.models import Quote

    # Create multiple quotes
    for i in range(5):
        quote = Quote(
            author_id=sample_user.id,
            content=f"Quote number {i}",
            is_daily=False
        )
        db_session.add(quote)
    db_session.commit()

    # Test limit
    query = """
    query {
        quotes(limit: 2, offset: 0) {
            content
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert len(data["data"]["quotes"]) == 2

    # Test offset
    query = """
    query {
        quotes(limit: 2, offset: 2) {
            content
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert len(data["data"]["quotes"]) == 2
