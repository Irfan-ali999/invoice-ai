from sqlalchemy import create_engine, Column, DateTime, Integer, func
from sqlalchemy.orm import declarative_base, sessionmaker, declared_attr
from config.config import settings
from datetime import datetime

# SQLAlchemy Engine creation with production-ready connection pool parameters
engine = create_engine(
    settings.SQLALCHEMY_DATABASE_URI,
    pool_size=settings.DB_POOL_SIZE,
    max_overflow=settings.DB_MAX_OVERFLOW,
    pool_recycle=settings.DB_POOL_RECYCLE,
    pool_timeout=settings.DB_POOL_TIMEOUT,
    pool_pre_ping=True,  # Test connections for liveness before issuing queries
    echo=False          # Turn on SQL statements echo for debugging locally if needed
)

# Session Factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Custom Base Model class that auto-generates table names and inserts ID/Timestamps
class CustomBase:
    # Auto-generate __tablename__ based on class name in lowercase
    @declared_attr
    def __tablename__(cls) -> str:
        name = cls.__name__.lower()
        if name.endswith("model"):
            name = name[:-5]
        # Append 's' for simple pluralization, can override manually
        return f"{name}s"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=func.now(), server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, 
        default=func.now(), 
        onupdate=func.now(), 
        server_default=func.now(), 
        nullable=False
    )

Base = declarative_base(cls=CustomBase)

# FastAPI dependency for getting DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
