"""Department CRUD operations."""

from typing import List, Optional

from sqlalchemy.orm import Session

from backend.models.department import Department
from backend.schemas.schemas import DepartmentCreate, DepartmentUpdate


class DepartmentCRUD:
    """Department database operations."""

    @staticmethod
    def get_all_departments(
        db: Session,
        skip: int = 0,
        limit: int = 10,
    ) -> List[Department]:
        """Get all departments."""
        return db.query(Department).offset(skip).limit(limit).all()

    @staticmethod
    def get_department_by_id(
        db: Session,
        department_id: int,
    ) -> Optional[Department]:
        """Get department by id."""
        return db.query(Department).filter(Department.id == department_id).first()

    @staticmethod
    def create_department(
        db: Session,
        data: DepartmentCreate,
    ) -> Department:
        """Create department."""
        dept: Department = Department(**data.model_dump())
        db.add(dept)
        db.commit()
        db.refresh(dept)
        return dept

    @staticmethod
    def update_department(
        db: Session,
        department_id: int,
        data: DepartmentUpdate,
    ) -> Optional[Department]:
        """Update department."""
        dept = DepartmentCRUD.get_department_by_id(db, department_id)
        if not dept:
            return None

        for key, val in data.model_dump(exclude_unset=True).items():
            setattr(dept, key, val)

        db.commit()
        db.refresh(dept)
        return dept

    @staticmethod
    def delete_department(
        db: Session,
        department_id: int,
    ) -> bool:
        """Delete department."""
        dept = DepartmentCRUD.get_department_by_id(db, department_id)
        if not dept:
            return False

        db.delete(dept)
        db.commit()
        return True
