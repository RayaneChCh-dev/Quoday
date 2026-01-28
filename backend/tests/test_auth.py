"""
Authentication tests
"""
import pytest


def test_register_new_user(client):
    """Test successful user registration"""
    query = """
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

    response = client.post("/graphql", json={"query": query})
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert "register" in data["data"]
    assert data["data"]["register"]["user"]["pseudo"] == "newuser"
    assert data["data"]["register"]["user"]["email"] == "newuser@example.com"
    assert "token" in data["data"]["register"]


def test_register_duplicate_email(client, sample_user):
    """Test registration fails with duplicate email"""
    query = """
    mutation {
        register(input: {
            pseudo: "anotheruser"
            email: "test@example.com"
            password: "password123"
        }) {
            token
            user {
                pseudo
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Email already registered" in str(data["errors"])


def test_register_duplicate_pseudo(client, sample_user):
    """Test registration fails with duplicate pseudo"""
    query = """
    mutation {
        register(input: {
            pseudo: "testuser"
            email: "another@example.com"
            password: "password123"
        }) {
            token
            user {
                pseudo
            }
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "errors" in data
    assert "Pseudo already taken" in str(data["errors"])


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
                pseudo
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
            pseudo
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
            pseudo
        }
    }
    """

    response = client.post("/graphql", json={"query": query})
    data = response.json()

    assert "data" in data
    assert data["data"]["me"] is None


# ==================== Google OAuth Tests ====================

def test_google_oauth_login_endpoint_exists(client):
    """Test that Google OAuth login endpoint exists"""
    response = client.get("/auth/google/login", follow_redirects=False)
    # Should redirect to Google OAuth or return 307
    assert response.status_code in [307, 308, 302]


def test_google_oauth_callback_new_user(client, db_session):
    """Test Google OAuth callback for new user (account creation)"""
    from unittest.mock import Mock, patch, AsyncMock
    from src.auth.jwt import decode_access_token

    # Mock the OAuth callback response
    mock_token = {
        'userinfo': {
            'email': 'newgoogleuser@gmail.com',
            'name': 'New Google User',
            'picture': 'https://example.com/avatar.jpg',
            'sub': 'google_123456789'
        }
    }

    with patch('src.routes.auth.oauth.google.authorize_access_token', new_callable=AsyncMock) as mock_oauth:
        mock_oauth.return_value = mock_token

        response = client.get("/auth/google/callback")
        
        # Check response
        assert response.status_code == 200
        data = response.json()
        
        # Verify token and user data are returned
        assert 'token' in data
        assert 'user' in data
        assert data['user']['email'] == 'newgoogleuser@gmail.com'
        assert data['user']['pseudo'] == 'New'  # First name as pseudo
        
        # Verify user was created in database
        from src.models import User
        user = db_session.query(User).filter(User.email == 'newgoogleuser@gmail.com').first()
        assert user is not None
        assert user.avatar_url == 'https://example.com/avatar.jpg'
        
        # Verify subscription was created
        from src.models import Subscription
        subscription = db_session.query(Subscription).filter(Subscription.user_id == user.id).first()
        assert subscription is not None
        assert subscription.plan == 'free'


def test_google_oauth_callback_existing_user(client, sample_user, db_session):
    """Test Google OAuth callback for existing user (login)"""
    from unittest.mock import patch, AsyncMock

    # Mock the OAuth callback response with existing user's email
    mock_token = {
        'userinfo': {
            'email': 'test@example.com',
            'name': 'Test User',
            'picture': 'https://example.com/new-avatar.jpg',
            'sub': 'google_987654321'
        }
    }

    with patch('src.routes.auth.oauth.google.authorize_access_token', new_callable=AsyncMock) as mock_oauth:
        mock_oauth.return_value = mock_token

        response = client.get("/auth/google/callback")
        
        # Check response
        assert response.status_code == 200
        data = response.json()
        
        # Verify user data is returned
        assert 'token' in data
        assert 'user' in data
        assert data['user']['email'] == 'test@example.com'
        assert data['user']['id'] == str(sample_user.id)
        
        # Verify no duplicate user was created
        from src.models import User
        users_count = db_session.query(User).filter(User.email == 'test@example.com').count()
        assert users_count == 1


def test_google_oauth_callback_no_email_error(client):
    """Test Google OAuth callback fails when email is not provided"""
    from unittest.mock import patch, AsyncMock

    # Mock the OAuth callback response WITHOUT email
    mock_token = {
        'userinfo': {
            'name': 'Test User',
            'picture': 'https://example.com/avatar.jpg',
            'sub': 'google_123456789'
        }
    }

    with patch('src.routes.auth.oauth.google.authorize_access_token', new_callable=AsyncMock) as mock_oauth:
        mock_oauth.return_value = mock_token

        response = client.get("/auth/google/callback")
        
        # Should return error
        assert response.status_code == 400
        data = response.json()
        assert 'detail' in data or 'errors' in data


def test_google_oauth_callback_unique_pseudo_generation(client, sample_user, db_session):
    """Test that unique pseudos are generated when multiple users have same first name"""
    from unittest.mock import patch, AsyncMock

    # First mock response - will create a user with pseudo "John"
    mock_token1 = {
        'userinfo': {
            'email': 'john1@gmail.com',
            'name': 'John Doe',
            'picture': 'https://example.com/john1.jpg',
            'sub': 'google_111111111'
        }
    }

    # Second mock response - also John, should get "John1" or similar
    mock_token2 = {
        'userinfo': {
            'email': 'john2@gmail.com',
            'name': 'John Smith',
            'picture': 'https://example.com/john2.jpg',
            'sub': 'google_222222222'
        }
    }

    with patch('src.routes.auth.oauth.google.authorize_access_token', new_callable=AsyncMock) as mock_oauth:
        # Create first John
        mock_oauth.return_value = mock_token1
        response1 = client.get("/auth/google/callback")
        data1 = response1.json()
        pseudo1 = data1['user']['pseudo']

        # Create second John
        mock_oauth.return_value = mock_token2
        response2 = client.get("/auth/google/callback")
        data2 = response2.json()
        pseudo2 = data2['user']['pseudo']

        # Verify both have different pseudos and contain "John" or are numbered
        assert pseudo1 != pseudo2
        from src.models import User
        john1 = db_session.query(User).filter(User.email == 'john1@gmail.com').first()
        john2 = db_session.query(User).filter(User.email == 'john2@gmail.com').first()
        assert john1 is not None
        assert john2 is not None
        assert john1.pseudo != john2.pseudo


def test_google_oauth_token_structure(client, sample_user, db_session):
    """Test that the returned JWT token is valid and contains user info"""
    from unittest.mock import patch, AsyncMock
    from src.auth.jwt import verify_token

    mock_token = {
        'userinfo': {
            'email': 'test@example.com',
            'name': 'Test User',
            'picture': 'https://example.com/avatar.jpg',
            'sub': 'google_987654321'
        }
    }

    with patch('src.routes.auth.oauth.google.authorize_access_token', new_callable=AsyncMock) as mock_oauth:
        mock_oauth.return_value = mock_token

        response = client.get("/auth/google/callback")
        data = response.json()
        
        # Verify and get user_id from JWT
        jwt_token = data['token']
        user_id = verify_token(jwt_token)
        
        # Verify JWT contains valid user_id
        assert user_id is not None


def test_google_oauth_subscription_created(client, db_session):
    """Test that a free subscription is automatically created for new OAuth users"""
    from unittest.mock import patch, AsyncMock
    from src.models import Subscription

    mock_token = {
        'userinfo': {
            'email': 'oauth_user@gmail.com',
            'name': 'OAuth User',
            'picture': 'https://example.com/avatar.jpg',
            'sub': 'google_333333333'
        }
    }

    with patch('src.routes.auth.oauth.google.authorize_access_token', new_callable=AsyncMock) as mock_oauth:
        mock_oauth.return_value = mock_token

        response = client.get("/auth/google/callback")
        data = response.json()
        
        # Verify subscription exists
        from src.models import User
        user = db_session.query(User).filter(User.email == 'oauth_user@gmail.com').first()
        subscription = db_session.query(Subscription).filter(Subscription.user_id == user.id).first()
        
        assert subscription is not None
        assert subscription.plan == 'free'
