"""
Quote functionality tests (using Citation model)
"""
import pytest


def test_create_quote_authenticated(client, auth_token):
    """Test creating a citation with authentication"""
    query = """
    mutation {
        createCitation(input: {
            msg: "This is a test quote"
        }) {
            id
            msg
            user {
                pseudo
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
    assert data["data"]["createCitation"]["msg"] == "This is a test quote"


def test_create_quote_unauthenticated(client):
    """Test creating a citation without authentication fails"""
    query = """
    mutation {
        createCitation(input: {
            msg: "This should fail"
        }) {
            id
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Authentication required" in str(data["errors"])


def test_get_quotes_feed(client, sample_citation):
    """Test getting quotes feed"""
    query = """
    query {
        quotesFeed(limit: 10, offset: 0) {
            id
            msg
            user {
                pseudo
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert "quotesFeed" in data["data"]
    assert len(data["data"]["quotesFeed"]) > 0


def test_get_daily_quote(client, db_session, sample_user):
    """Test getting daily quote"""
    from src.models import Citation

    # Create a daily quote
    daily_quote = Citation(
        user_id=sample_user.id,
        msg="Daily inspiration",
        is_daily=True
    )
    db_session.add(daily_quote)
    db_session.commit()

    query = """
    query {
        dailyQuote {
            id
            msg
            isDaily
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert data["data"]["dailyQuote"]["msg"] == "Daily inspiration"
    assert data["data"]["dailyQuote"]["isDaily"] is True


def test_quotes_pagination(client, db_session, sample_user):
    """Test quotes feed pagination"""
    from src.models import Citation

    # Create multiple quotes
    for i in range(5):
        quote = Citation(
            user_id=sample_user.id,
            msg=f"Quote number {i}",
            is_daily=False
        )
        db_session.add(quote)
    db_session.commit()

    # Test limit
    query = """
    query {
        quotesFeed(limit: 2, offset: 0) {
            msg
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert len(data["data"]["quotesFeed"]) == 2

    # Test offset
    query = """
    query {
        quotesFeed(limit: 2, offset: 2) {
            msg
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert len(data["data"]["quotesFeed"]) == 2
