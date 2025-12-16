"""
Database engine, session, and dependency utilities.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# ▶ Database URL (Move to .env in final structure)
DATABASE_URL = "postgresql://postgres:Smit1515@localhost/employee_db"


# ▶ SQLAlchemy Engine & Session
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# ▶ Base class for all ORM models
Base = declarative_base()


# ▶ Dependency for FastAPI
def get_db():
    """Database session dependency."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
