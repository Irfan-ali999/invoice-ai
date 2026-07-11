import sys
from pathlib import Path
from loguru import logger
from config.config import settings

# Base directory for logs configured dynamically
LOG_DIR = Path(settings.LOG_DIR)
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Standard Log Format
LOG_FORMAT = (
    "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
    "<level>{level: <8}</level> | "
    "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
    "<level>{message}</level>"
)

# Clear existing loguru handlers
logger.remove()

# 1. Console Output Handler
logger.add(
    sys.stderr,
    format=LOG_FORMAT,
    level=settings.LOG_LEVEL,
    enqueue=True
)

# Filter functions for routing logs
def make_filter(log_type: str):
    def filter_record(record):
        if record["level"].name in ["ERROR", "CRITICAL"]:
            return False
        return record["extra"].get("log_type") == log_type
    return filter_record

def error_filter(record):
    return record["level"].name in ["ERROR", "CRITICAL"]

def app_filter(record):
    if record["level"].name in ["ERROR", "CRITICAL"]:
        return False
    l_type = record["extra"].get("log_type", "app")
    return l_type == "app"

# Configure log file writers dynamically via Settings config
logger.add(
    LOG_DIR / "api.log",
    format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {name}:{function}:{line} - {message}",
    level=settings.LOG_LEVEL,
    filter=make_filter("api"),
    rotation=settings.LOG_ROTATION,
    retention=settings.LOG_RETENTION,
    enqueue=True
)

logger.add(
    LOG_DIR / "database.log",
    format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {name}:{function}:{line} - {message}",
    level=settings.LOG_LEVEL,
    filter=make_filter("db"),
    rotation=settings.LOG_ROTATION,
    retention=settings.LOG_RETENTION,
    enqueue=True
)

logger.add(
    LOG_DIR / "application.log",
    format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {name}:{function}:{line} - {message}",
    level=settings.LOG_LEVEL,
    filter=app_filter,
    rotation=settings.LOG_ROTATION,
    retention=settings.LOG_RETENTION,
    enqueue=True
)

logger.add(
    LOG_DIR / "errors.log",
    format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {name}:{function}:{line} - {message}\n{exception}",
    level="ERROR",
    filter=error_filter,
    rotation=settings.LOG_ROTATION,
    retention=settings.LOG_RETENTION,
    enqueue=True
)

# Helper loggers
api_logger = logger.bind(log_type="api")
db_logger = logger.bind(log_type="db")
app_logger = logger.bind(log_type="app")
error_logger = logger.bind(log_type="error")
