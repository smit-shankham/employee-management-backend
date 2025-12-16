"""
Pydantic schemas for authentication, employees, employee info, departments, and projects.
"""

from pydantic import BaseModel, EmailStr
from typing import Optional




class TokenResponse(BaseModel):
    """Response model for JWT token issuance."""
    access_token: str
    token_type: str = "bearer"


class AdminLogin(BaseModel):
    """Schema for admin login request."""
    email: EmailStr
    password: str


class AdminCreate(BaseModel):
    """Schema for creating a new admin."""
    email: EmailStr
    password: str


class AdminResponse(BaseModel):
    """Response schema representing an admin."""
    id: int
    email: str

    class Config:
        from_attributes = True




class EmployeeBase(BaseModel):
    """Base employee schema containing shared fields."""
    name: str
    position: str
    salary: float
    department_id: int


class EmployeeCreate(EmployeeBase):
    """Schema for creating a new employee."""
    pass


class EmployeeUpdate(BaseModel):
    """Schema for updating employee details."""
    name: Optional[str] = None
    position: Optional[str] = None
    salary: Optional[float] = None
    department_id: Optional[int] = None


class EmployeeResponse(EmployeeBase):
    """Response schema representing an employee."""
    id: int

    class Config:
        from_attributes = True




class EmployeeInfoBase(BaseModel):
    """Base schema for employee additional information."""
    address: str
    phone: str
    emergency_phone: str
    joining_date: str
    employee_id: int


class EmployeeInfoCreate(EmployeeInfoBase):
    """Schema for creating employee extra info."""
    pass


class EmployeeInfoUpdate(BaseModel):
    """Schema for partially updating employee extra info."""
    address: Optional[str] = None
    phone: Optional[str] = None
    emergency_phone: Optional[str] = None
    joining_date: Optional[str] = None


class EmployeeInfoResponse(EmployeeInfoBase):
    """Response schema for employee extra info."""
    id: int

    class Config:
        from_attributes = True
        extra = "ignore"




class DepartmentBase(BaseModel):
    """Base schema for department data."""
    name: str


class DepartmentCreate(DepartmentBase):
    """Schema for creating a new department."""
    pass


class DepartmentUpdate(BaseModel):
    """Schema for updating department details."""
    name: Optional[str] = None


class DepartmentResponse(DepartmentBase):
    """Response schema representing a department."""
    id: int

    class Config:
        from_attributes = True




class ProjectBase(BaseModel):
    """Base schema for project data."""
    project_name: str
    department_id: int


class ProjectCreate(ProjectBase):
    """Schema for creating a new project."""
    pass


class ProjectUpdate(BaseModel):
    """Schema for updating project details."""
    project_name: Optional[str] = None
    department_id: Optional[int] = None


class ProjectResponse(ProjectBase):
    """Response schema representing a project."""
    id: int

    class Config:
        from_attributes = True
