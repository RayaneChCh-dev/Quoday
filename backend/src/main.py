"""
Quoday API - FastAPI + GraphQL Backend
Main application entry point
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter
import strawberry
from contextlib import asynccontextmanager

from .config.settings import get_settings
from .config.database import get_db, init_db
from .resolvers import Query, Mutation

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup/shutdown events
    """
    # Startup: Initialize database
    print("🚀 Starting Quoday API...")
    print(f"📊 Initializing database...")
    init_db()
    print("✅ Database initialized")
    yield
    # Shutdown
    print("👋 Shutting down Quoday API...")


# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="GraphQL API for Quoday - Quote sharing social platform",
    lifespan=lifespan
)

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


# Context getter for GraphQL
async def get_context(request: Request):
    """
    Create context for GraphQL resolvers
    Contains request and database session
    """
    return {
        "request": request,
        "db": next(get_db())
    }


# Create GraphQL router
graphql_app = GraphQLRouter(
    schema,
    context_getter=get_context
)

# Mount GraphQL endpoint
app.include_router(graphql_app, prefix="/graphql")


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
