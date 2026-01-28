"""
Subscription tests - Testing subscription mutations and queries
"""
import pytest


def test_my_subscription_free(client, auth_token):
    """Test getting subscription for free user"""
    query = """
    query {
        mySubscription {
            id
            userId
            plan
            startedAt
            endsAt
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
    assert "mySubscription" in data["data"]
    assert data["data"]["mySubscription"]["plan"] == "free"


def test_my_subscription_premium(client, premium_auth_token):
    """Test getting subscription for premium user"""
    query = """
    query {
        mySubscription {
            id
            userId
            plan
            startedAt
            endsAt
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query},
        headers={"Authorization": f"Bearer {premium_auth_token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert "mySubscription" in data["data"]
    assert data["data"]["mySubscription"]["plan"] == "premium"


def test_my_subscription_unauthenticated(client):
    """Test getting subscription without authentication"""
    query = """
    query {
        mySubscription {
            plan
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "data" in data
    assert data["data"]["mySubscription"] is None


def test_upgrade_to_premium_success(client, auth_token):
    """Test upgrading from free to premium"""
    query = """
    mutation {
        upgradeToPremium {
            id
            userId
            plan
            startedAt
            endsAt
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
    assert "upgradeToPremium" in data["data"]
    assert data["data"]["upgradeToPremium"]["plan"] == "premium"


def test_upgrade_to_premium_already_premium(client, premium_auth_token):
    """Test upgrading when already premium"""
    query = """
    mutation {
        upgradeToPremium {
            plan
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query},
        headers={"Authorization": f"Bearer {premium_auth_token}"}
    )

    data = response.json()
    assert "errors" in data
    assert "Already subscribed to premium" in str(data["errors"])


def test_upgrade_to_premium_unauthenticated(client):
    """Test upgrading without authentication"""
    query = """
    mutation {
        upgradeToPremium {
            plan
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Authentication required" in str(data["errors"])


def test_downgrade_to_free_success(client, premium_auth_token):
    """Test downgrading from premium to free"""
    query = """
    mutation {
        downgradeToFree {
            id
            userId
            plan
            startedAt
            endsAt
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query},
        headers={"Authorization": f"Bearer {premium_auth_token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert "downgradeToFree" in data["data"]
    assert data["data"]["downgradeToFree"]["plan"] == "free"


def test_downgrade_to_free_already_free(client, auth_token):
    """Test downgrading when already free"""
    query = """
    mutation {
        downgradeToFree {
            plan
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query},
        headers={"Authorization": f"Bearer {auth_token}"}
    )

    data = response.json()
    assert "errors" in data
    assert "Already on free plan" in str(data["errors"])


def test_downgrade_to_free_unauthenticated(client):
    """Test downgrading without authentication"""
    query = """
    mutation {
        downgradeToFree {
            plan
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Authentication required" in str(data["errors"])


def test_subscription_flow(client, auth_token):
    """Test full subscription flow: free -> premium -> free"""

    # 1. Check initial free subscription
    query_subscription = """
    query {
        mySubscription {
            plan
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query_subscription},
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    data = response.json()
    assert data["data"]["mySubscription"]["plan"] == "free"

    # 2. Upgrade to premium
    mutation_upgrade = """
    mutation {
        upgradeToPremium {
            plan
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": mutation_upgrade},
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    data = response.json()
    assert data["data"]["upgradeToPremium"]["plan"] == "premium"

    # 3. Verify premium subscription
    response = client.post(
        "/graphql",
        json={"query": query_subscription},
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    data = response.json()
    assert data["data"]["mySubscription"]["plan"] == "premium"

    # 4. Downgrade to free
    mutation_downgrade = """
    mutation {
        downgradeToFree {
            plan
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": mutation_downgrade},
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    data = response.json()
    assert data["data"]["downgradeToFree"]["plan"] == "free"

    # 5. Verify back to free
    response = client.post(
        "/graphql",
        json={"query": query_subscription},
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    data = response.json()
    assert data["data"]["mySubscription"]["plan"] == "free"


def test_register_creates_free_subscription(client):
    """Test that registering a new user creates a free subscription"""
    mutation = """
    mutation {
        register(input: {
            pseudo: "newuser"
            email: "newuser@example.com"
            password: "password123"
        }) {
            token
            user {
                id
                pseudo
                email
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": mutation})
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert "register" in data["data"]
    token = data["data"]["register"]["token"]

    # Check that subscription was created
    query = """
    query {
        mySubscription {
            plan
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query},
        headers={"Authorization": f"Bearer {token}"}
    )

    data = response.json()
    assert data["data"]["mySubscription"]["plan"] == "free"
