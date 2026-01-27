"""
Pytest configuration and fixtures
"""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from src.main import app
from src.config.database import Base, get_db
from src.models import User, Quote, Like, Comment
from src.auth.password import hash_password


# Test database URL (use in-memory SQLite for tests)
TEST_DATABASE_URL = "sqlite:///./test.db"

# Create test engine
engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create test session factory
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """
    Create a fresh database session for each test
    """
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """
    Create a test client with database override
    """
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def sample_user(db_session):
    """
    Create a sample user for testing
    """
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash=hash_password("password123"),
        avatar_url="https://example.com/avatar.jpg"
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def auth_token(client, sample_user):
    """
    Get authentication token for sample user
    """
    query = """
    mutation {
        login(input: {
            email: "test@example.com"
            password: "password123"
        }) {
            token
        }
    }
    """
    response = client.post("/graphql", json={"query": query})
    data = response.json()
    return data["data"]["login"]["token"]


@pytest.fixture
def sample_quote(db_session, sample_user):
    """
    Create a sample quote for testing
    """
    quote = Quote(
        author_id=sample_user.id,
        content="This is a test quote",
        is_daily=False
    )
    db_session.add(quote)
    db_session.commit()
    db_session.refresh(quote)
    return quote
