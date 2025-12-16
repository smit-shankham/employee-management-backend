"""
Department model definition.
"""

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from backend.database.database import Base


class Department(Base):
    """Department table."""
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)

    employees = relationship("Employee", back_populates="department")
    projects = relationship("Project", back_populates="department")
