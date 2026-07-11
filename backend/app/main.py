from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import get_db

from config.config import settings
from config.logger import logger, app_logger
from middlewares.logging_middleware import LoggingMiddleware
from api.v1.router import api_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Add custom request-response logging middleware
app.add_middleware(LoggingMiddleware)

# CORS middleware configuration
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Include V1 API Routers
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/", response_model=dict)
def read_root():
    """
    Root endpoint verifying server run status.
    """
    app_logger.info("Root endpoint accessed")
    return {
        "status": "running",
        "application": settings.PROJECT_NAME,
        "version": settings.VERSION
    }

@app.get("/db-test", response_model=dict)
def test_db_root(db: Session = Depends(get_db)):
    """
    Root level database connection verification endpoint.
    """
    try:
        result = db.execute(text("SELECT VERSION()"))
        version = result.scalar()
        return {
            "status": "success",
            "connection": "established",
            "version": version,
            "message": "Database connection verified from root context!"
        }
    except Exception as e:
        return {
            "status": "error",
            "connection": "failed",
            "error": str(e)
        }

@app.get("/config", response_model=dict)
def get_public_config():
    """
    Returns public configurations, masking secrets for security.
    """
    return {
        "PROJECT_NAME": settings.PROJECT_NAME,
        "VERSION": settings.VERSION,
        "ENV": settings.ENV,
        "DEBUG": settings.DEBUG,
        "APP_PORT": settings.APP_PORT,
        "BACKEND_CORS_ORIGINS": settings.BACKEND_CORS_ORIGINS,
        "DB_HOST": settings.DB_HOST,
        "DB_PORT": settings.DB_PORT,
        "DB_NAME": settings.DB_NAME,
        "DB_USER": settings.DB_USER,
        "DB_POOL_SIZE": settings.DB_POOL_SIZE,
        "LOG_LEVEL": settings.LOG_LEVEL,
        "LOG_DIR": settings.LOG_DIR,
        "JWT_ALGORITHM": settings.ALGORITHM,
        "ACCESS_TOKEN_EXPIRE_MINUTES": settings.ACCESS_TOKEN_EXPIRE_MINUTES,
        "GOOGLE_DRIVE_FOLDER_ID": settings.GOOGLE_DRIVE_FOLDER_ID,
        "SMTP_HOST": settings.SMTP_HOST,
        "SMTP_PORT": settings.SMTP_PORT,
        "SMTP_FROM_EMAIL": settings.SMTP_FROM_EMAIL,
        # Masked passwords & credentials
        "DB_PASSWORD": "●●●●●●●●" if settings.DB_PASSWORD else None,
        "SECRET_KEY": "●●●●●●●●" if settings.SECRET_KEY else None,
        "OPENAI_API_KEY_CONFIGURED": bool(settings.OPENAI_API_KEY and settings.OPENAI_API_KEY != "your_openai_api_key_here"),
        "ANTHROPIC_API_KEY_CONFIGURED": bool(settings.ANTHROPIC_API_KEY and settings.ANTHROPIC_API_KEY != "your_anthropic_api_key_here"),
        "GEMINI_API_KEY_CONFIGURED": bool(settings.GEMINI_API_KEY and settings.GEMINI_API_KEY != "your_gemini_api_key_here")
    }
