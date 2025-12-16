"""
Database models for admin, departments, employees, employee info, and projects.
"""

from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from backend.database.database import Base


class Admin(Base):
    """Represents an admin user in the system."""

    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)   # FIXED → matches create_admin(), login()


class Department(Base):
    """Represents an organizational department."""

    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)

    employees = relationship(
        "Employee",
        back_populates="department_ref",
        doc="List of employees belonging to this department."
    )

    projects = relationship(
        "Project",
        back_populates="department_ref",
        doc="Projects assigned to this department."
    )


class Employee(Base):
    """Represents an employee with basic details."""

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    position = Column(String(255), nullable=False)
    salary = Column(Float, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)

    department_ref = relationship(
        "Department",
        back_populates="employees",
        doc="Department this employee belongs to."
    )

    employee_info = relationship(
        "EmployeeInfo",
        back_populates="employee_ref",
        uselist=False,
        cascade="all, delete-orphan",
        doc="Additional information linked to this employee."
    )


class EmployeeInfo(Base):
    """Represents additional informational details about an employee."""

    __tablename__ = "employee_info"

    id = Column(Integer, primary_key=True, index=True)
    address = Column(String(255))
    phone = Column(String(50))
    emergency_phone = Column(String(50))
    joining_date = Column(String(50))

    employee_id = Column(Integer, ForeignKey("employees.id"), unique=True, nullable=False)

    employee_ref = relationship(
        "Employee",
        back_populates="employee_info",
        doc="Employee to whom this additional info belongs."
    )


class Project(Base):
    """Represents a project assigned to a department."""

    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String(255), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)

    department_ref = relationship(
        "Department",
        back_populates="projects",
        doc="Department responsible for this project."
    )
