"""Employee CRUD operations."""

from typing import List, Optional

from sqlalchemy.orm import Session

from backend.models.employee import Employee
from backend.schemas.schemas import EmployeeCreate, EmployeeUpdate


class EmployeeCRUD:
    """Employee database operations."""

    @staticmethod
    def get_all_employees(
        db: Session,
        skip: int = 0,
        limit: int = 10,
    ) -> List[Employee]:
        """Get all employees."""
        return db.query(Employee).offset(skip).limit(limit).all()

    @staticmethod
    def get_employee_by_id(
        db: Session,
        employee_id: int,
    ) -> Optional[Employee]:
        """Get employee by id."""
        return db.query(Employee).filter(Employee.id == employee_id).first()

    @staticmethod
    def create_employee(
        db: Session,
        data: EmployeeCreate,
    ) -> Employee:
        """Create employee."""
        emp: Employee = Employee(**data.model_dump())
        db.add(emp)
        db.commit()
        db.refresh(emp)
        return emp

    @staticmethod
    def update_employee(
        db: Session,
        employee_id: int,
        data: EmployeeUpdate,
    ) -> Optional[Employee]:
        """Update employee."""
        emp = EmployeeCRUD.get_employee_by_id(db, employee_id)
        if not emp:
            return None

        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(emp, key, value)

        db.commit()
        db.refresh(emp)
        return emp

    @staticmethod
    def delete_employee(
        db: Session,
        employee_id: int,
    ) -> bool:
        """Delete employee."""
        emp = EmployeeCRUD.get_employee_by_id(db, employee_id)
        if not emp:
            return False

        db.delete(emp)
        db.commit()
        return True
