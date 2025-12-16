"""
EmployeeInfo model definition.
"""

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from backend.database.database import Base


class EmployeeInfo(Base):
    """Employee additional info table."""
    __tablename__ = "employee_info"

    id = Column(Integer, primary_key=True, index=True)
    address = Column(String)
    phone = Column(String)
    emergency_phone = Column(String)
    joining_date = Column(String)
    employee_id = Column(Integer, ForeignKey("employees.id"))

    employee = relationship("Employee", back_populates="info")
