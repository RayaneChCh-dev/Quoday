"""
Quoday API - FastAPI + GraphQL Backend
Main application entry point - Version refactorisée avec middleware GraphQL
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.sessions import SessionMiddleware
from strawberry.fastapi import GraphQLRouter
import strawberry
from contextlib import asynccontextmanager

from .config.settings import get_settings
from .config.database import init_db
from .resolvers import Query, Mutation
from .graphql import get_graphql_context
from .routes import auth_router

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup/shutdown events
    """
    # Startup: Initialize database
    print("[START] Starting Quoday API...")
    print("[DB] Initializing database...")
    init_db()
    print("[OK] Database initialized")
    print("[AUTH] GraphQL Auth Middleware: ENABLED")
    print("[ENDPOINT] GraphQL endpoint: http://localhost:8000/graphql")
    yield
    # Shutdown
    print("[STOP] Shutting down Quoday API...")


# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="GraphQL API for Quoday - Quote sharing social platform",
    lifespan=lifespan
)

# Add SessionMiddleware for OAuth
app.add_middleware(SessionMiddleware, secret_key=settings.JWT_SECRET)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Create GraphQL schema
schema = strawberry.Schema(query=Query, mutation=Mutation)


# Create GraphQL router avec le nouveau context middleware
# Le context middleware injecte automatiquement current_user dans le context
graphql_app = GraphQLRouter(
    schema,
    context_getter=get_graphql_context
)

# Mount GraphQL endpoint
app.include_router(graphql_app, prefix="/graphql")

# Mount REST authentication routes (OAuth)
app.include_router(auth_router)


@app.get("/")
async def root():
    """Root endpoint for health check"""
    return {
        "message": "Welcome to Quoday API v2.0",
        "version": settings.APP_VERSION,
        "graphql_endpoint": "/graphql",
        "graphql_tester": "/test",
        "documentation": "/docs"
    }


@app.get("/test")
async def graphql_tester():
    """Serve GraphQL test interface"""
    from fastapi.responses import FileResponse
    import os

    # Get the static file path
    current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    static_file = os.path.join(current_dir, "static", "graphql-test.html")

    return FileResponse(static_file)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "quoday-api"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
