"""
Admin model definition.
"""

from sqlalchemy import Column, Integer, String

from backend.database.database import Base


class Admin(Base):
    """Admin user table."""
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
