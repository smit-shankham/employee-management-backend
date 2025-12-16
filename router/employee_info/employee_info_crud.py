"""EmployeeInfo CRUD operations."""

from typing import List, Optional

from sqlalchemy.orm import Session

from backend.models.employee_info import EmployeeInfo
from backend.schemas.schemas import EmployeeInfoCreate, EmployeeInfoUpdate


class EmployeeInfoCRUD:
    """EmployeeInfo database operations."""

    @staticmethod
    def get_all_employee_info(
        db: Session,
        skip: int = 0,
        limit: int = 10,
    ) -> List[EmployeeInfo]:
        """Get all employee info."""
        return db.query(EmployeeInfo).offset(skip).limit(limit).all()

    @staticmethod
    def get_employee_info_by_id(
        db: Session,
        info_id: int,
    ) -> Optional[EmployeeInfo]:
        """Get employee info by id."""
        return db.query(EmployeeInfo).filter(EmployeeInfo.id == info_id).first()

    @staticmethod
    def create_employee_info(
        db: Session,
        data: EmployeeInfoCreate,
    ) -> EmployeeInfo:
        """Create employee info."""
        info: EmployeeInfo = EmployeeInfo(**data.model_dump())
        db.add(info)
        db.commit()
        db.refresh(info)
        return info

    @staticmethod
    def update_employee_info(
        db: Session,
        info_id: int,
        data: EmployeeInfoUpdate,
    ) -> Optional[EmployeeInfo]:
        """Update employee info."""
        info = EmployeeInfoCRUD.get_employee_info_by_id(db, info_id)
        if not info:
            return None

        for key, val in data.model_dump(exclude_unset=True).items():
            setattr(info, key, val)

        db.commit()
        db.refresh(info)
        return info

    @staticmethod
    def delete_employee_info(
        db: Session,
        info_id: int,
    ) -> bool:
        """Delete employee info."""
        info = EmployeeInfoCRUD.get_employee_info_by_id(db, info_id)
        if not info:
            return False

        db.delete(info)
        db.commit()
        return True
