from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from app.config import settings
from app.api.routes import auth, chat, courses, users
from app.api.routes import recommendations, analytics
from app.api.error_handlers import register_error_handlers
from app.middleware.request_logging import RequestLoggingMiddleware, APIGatewayMiddleware


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# -------------------------
# App Lifecycle
# -------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting BharatSkill Copilot API")

    from app.database import init_db
    init_db()

    logger.info("Database initialized")

    yield

    logger.info("Shutting down BharatSkill Copilot API")


# -------------------------
# App Init
# -------------------------
app = FastAPI(
    title="BharatSkill Copilot API",
    description="AI-powered learning platform for Indian students",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    openapi_url="/api/openapi.json"
)


# -------------------------
# CORS
# -------------------------
origins = [
    "http://localhost:3000",
    "http://localhost:3001"
]

if settings.FRONTEND_URL:
    origins.append(settings.FRONTEND_URL)


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------
# Custom Middleware
# -------------------------
app.add_middleware(APIGatewayMiddleware)
app.add_middleware(RequestLoggingMiddleware)


# -------------------------
# Error Handlers
# -------------------------
register_error_handlers(app)


# -------------------------
# Routes
# -------------------------
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])
app.include_router(courses.router, prefix="/api/courses", tags=["Courses"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(recommendations.router, prefix="/api/recommendations", tags=["Recommendations"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])


# -------------------------
# Health
# -------------------------
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "BharatSkill Copilot API",
        "version": "1.0.0"
    }


@app.get("/")
async def root():
    return {
        "message": "Welcome to BharatSkill Copilot API",
        "docs": "/api/docs",
        "health": "/health"
    }


# -------------------------
# Local Run
# -------------------------
if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
