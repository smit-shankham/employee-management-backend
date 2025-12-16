"""Employee routes."""

from typing import Any, Dict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.database import get_db
from backend.router.employee.employees_crud import EmployeeCRUD
from backend.schemas.schemas import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse,
)
from backend.services.auth_service import AuthService
from backend.utils.helper import success, error


class EmployeeRouter:
    """Employee routes."""

    def __init__(self) -> None:
        self.router: APIRouter = APIRouter(
            prefix="/employees",
            tags=["Employees"],
        )

        self.router.get("")(self.get_all)
        self.router.get("/{employee_id}")(self.get_by_id)
        self.router.post("")(self.create)
        self.router.put("/{employee_id}")(self.update)
        self.router.delete("/{employee_id}")(self.delete)

    async def get_all(
        self,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
        skip: int = 0,
        limit: int = 10,
    ) -> Dict[str, Any]:
        """List employees."""
        employees = EmployeeCRUD.get_all_employees(db,skip,limit)
        data = [EmployeeResponse.from_orm(e).model_dump() for e in employees]
        return success("EMPLOYEE_LIST", data)

    async def get_by_id(
        self,
        employee_id: int,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Get employee."""
        employee = EmployeeCRUD.get_employee_by_id(db, employee_id)

        if not employee:
            return error("EMPLOYEE_NOT_FOUND")

        data = EmployeeResponse.from_orm(employee).model_dump()
        return success("EMPLOYEE_DETAILS", data)

    async def create(
        self,
        data: EmployeeCreate,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Create employee."""
        employee = EmployeeCRUD.create_employee(db, data)
        data = EmployeeResponse.from_orm(employee).model_dump()
        return success("EMPLOYEE_CREATED", data)

    async def update(
        self,
        employee_id: int,
        data: EmployeeUpdate,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Update employee."""
        employee = EmployeeCRUD.update_employee(db, employee_id, data)

        if not employee:
            return error("EMPLOYEE_NOT_FOUND")

        data = EmployeeResponse.from_orm(employee).model_dump()
        return success("EMPLOYEE_UPDATED", data)

    async def delete(
        self,
        employee_id: int,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Delete employee."""
        deleted = EmployeeCRUD.delete_employee(db, employee_id)

        if not deleted:
            return error("EMPLOYEE_NOT_FOUND")

        return success("EMPLOYEE_DELETED", {"employee_id": employee_id})


employee_router: APIRouter = EmployeeRouter().router
