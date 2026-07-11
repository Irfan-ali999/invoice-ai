from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from loguru import logger
from database import get_db

router = APIRouter()

@router.get("/health", response_model=dict)
def check_health(db: Session = Depends(get_db)):
    """
    Checking the system health, including database connectivity validation.
    """
    logger.info("Health check endpoint triggered")
    db_status = "connected"
    try:
        # Execute basic ping query to verify database is responsive
        db.execute(text("SELECT 1"))
    except Exception as e:
        logger.error(f"Database health check failed: {e}")
        db_status = f"unreachable: {str(e)}"

    return {
        "status": "healthy" if db_status == "connected" else "degraded",
        "database": db_status,
        "services": {
            "ocr": "ready",
            "ai_extractor": "ready"
        }
    }

@router.get("/health/test-db", response_model=dict)
def test_db_connection(db: Session = Depends(get_db)):
    """
    Connection Test Endpoint.
    Attempts to perform a query and fetch MySQL version info.
    """
    logger.info("Dedicated connection test endpoint triggered")
    try:
        result = db.execute(text("SELECT VERSION()"))
        version = result.scalar()
        return {
            "status": "success",
            "connection": "established",
            "version": version,
            "message": "Database configuration is valid and connection pool is responsive."
        }
    except Exception as e:
        logger.error(f"Connection test failed: {e}")
        return {
            "status": "error",
            "connection": "failed",
            "error": str(e),
            "message": "Could not connect to the database server. Check credentials."
        }
