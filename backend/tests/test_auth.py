"""
Authentication tests
"""
import pytest


def test_register_new_user(client):
    """Test successful user registration"""
    query = """
    mutation {
        register(input: {
            username: "newuser"
            email: "newuser@example.com"
            password: "password123"
        }) {
            token
            user {
                id
                username
                email
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert "register" in data["data"]
    assert data["data"]["register"]["user"]["username"] == "newuser"
    assert data["data"]["register"]["user"]["email"] == "newuser@example.com"
    assert "token" in data["data"]["register"]


def test_register_duplicate_email(client, sample_user):
    """Test registration fails with duplicate email"""
    query = """
    mutation {
        register(input: {
            username: "anotheruser"
            email: "test@example.com"
            password: "password123"
        }) {
            token
            user {
                username
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Email already registered" in str(data["errors"])


def test_register_duplicate_username(client, sample_user):
    """Test registration fails with duplicate username"""
    query = """
    mutation {
        register(input: {
            username: "testuser"
            email: "another@example.com"
            password: "password123"
        }) {
            token
            user {
                username
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Username already taken" in str(data["errors"])


def test_login_success(client, sample_user):
    """Test successful login"""
    query = """
    mutation {
        login(input: {
            email: "test@example.com"
            password: "password123"
        }) {
            token
            user {
                id
                username
                email
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert "login" in data["data"]
    assert data["data"]["login"]["user"]["email"] == "test@example.com"
    assert "token" in data["data"]["login"]


def test_login_invalid_email(client):
    """Test login fails with invalid email"""
    query = """
    mutation {
        login(input: {
            email: "nonexistent@example.com"
            password: "password123"
        }) {
            token
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Invalid email or password" in str(data["errors"])


def test_login_invalid_password(client, sample_user):
    """Test login fails with invalid password"""
    query = """
    mutation {
        login(input: {
            email: "test@example.com"
            password: "wrongpassword"
        }) {
            token
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Invalid email or password" in str(data["errors"])


def test_me_query_authenticated(client, auth_token):
    """Test me query with valid authentication"""
    query = """
    query {
        me {
            id
            username
            email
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
    assert "me" in data["data"]
    assert data["data"]["me"]["email"] == "test@example.com"


def test_me_query_unauthenticated(client):
    """Test me query without authentication"""
    query = """
    query {
        me {
            id
            username
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "data" in data
    assert data["data"]["me"] is None
