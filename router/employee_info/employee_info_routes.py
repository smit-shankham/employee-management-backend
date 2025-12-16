"""Employee info routes."""

from typing import Any, Dict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.database import get_db
from backend.router.employee_info.employee_info_crud import EmployeeInfoCRUD
from backend.schemas.schemas import (
    EmployeeInfoCreate,
    EmployeeInfoUpdate,
    EmployeeInfoResponse,
)
from backend.services.auth_service import AuthService
from backend.utils.helper import success, error


class EmployeeInfoRouter:
    """Employee info routes."""

    def __init__(self) -> None:
        self.router: APIRouter = APIRouter(
            prefix="/employee_info",
            tags=["Employee Info"],
        )

        self.router.get("")(self.list_employee_info)
        self.router.get("/{info_id}")(self.get_employee_info)
        self.router.post("")(self.create_new_info)
        self.router.put("/{info_id}")(self.update_info)
        self.router.delete("/{info_id}")(self.delete_info)

    async def list_employee_info(
        self,
        skip: int = 0,
        limit: int = 10,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """List employee info."""
        records = EmployeeInfoCRUD.get_all_employee_info(db, skip, limit)
        data = [EmployeeInfoResponse.from_orm(rec).model_dump() for rec in records]
        return success("EMPLOYEE_INFO_LIST", data)

    async def get_employee_info(
        self,
        info_id: int,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Get employee info."""
        rec = EmployeeInfoCRUD.get_employee_info_by_id(db, info_id)

        if not rec:
            return error("EMPLOYEE_INFO_NOT_FOUND")

        data = EmployeeInfoResponse.from_orm(rec).model_dump()
        return success("EMPLOYEE_INFO_DETAILS", data)

    async def create_new_info(
        self,
        data: EmployeeInfoCreate,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Create employee info."""
        rec = EmployeeInfoCRUD.create_employee_info(db, data)
        data = EmployeeInfoResponse.from_orm(rec).model_dump()
        return success("EMPLOYEE_INFO_CREATED", data)

    async def update_info(
        self,
        info_id: int,
        data: EmployeeInfoUpdate,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Update employee info."""
        rec = EmployeeInfoCRUD.update_employee_info(db, info_id, data)

        if not rec:
            return error("EMPLOYEE_INFO_NOT_FOUND")

        data = EmployeeInfoResponse.from_orm(rec).model_dump()
        return success("EMPLOYEE_INFO_UPDATED", data)

    async def delete_info(
        self,
        info_id: int,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Delete employee info."""
        deleted = EmployeeInfoCRUD.delete_employee_info(db, info_id)

        if not deleted:
            return error("EMPLOYEE_INFO_NOT_FOUND")

        return success("EMPLOYEE_INFO_DELETED", {"info_id": info_id})


employee_info_router: APIRouter = EmployeeInfoRouter().router
