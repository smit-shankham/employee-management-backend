"""Department routes."""

from typing import Any, Dict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.database import get_db
from backend.router.department.departments_crud import DepartmentCRUD
from backend.schemas.schemas import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse,
)
from backend.services.auth_service import AuthService
from backend.utils.helper import success, error


class DepartmentRouter:
    """Department routes."""

    def __init__(self) -> None:
        self.router: APIRouter = APIRouter(
            prefix="/departments",
            tags=["Departments"],
        )

        self.router.get("")(self.list_departments)
        self.router.get("/{department_id}")(self.get_department)
        self.router.post("")(self.create_new_department)
        self.router.put("/{department_id}")(self.update_department_route)
        self.router.delete("/{department_id}")(self.delete_department_route)

    async def list_departments(
        self,
        current_user: Any = Depends(AuthService.get_current_user),
        skip: int = 0,
        limit: int = 10,
        db: Session = Depends(get_db),
    ) -> Dict[str, Any]:
        """List departments."""
        deps = DepartmentCRUD.get_all_departments(db, skip, limit)
        data = [DepartmentResponse.from_orm(d).model_dump() for d in deps]
        return success("DEPARTMENTS_LIST", data)

    async def get_department(
        self,
        department_id: int,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Get department."""
        dep = DepartmentCRUD.get_department_by_id(db, department_id)

        if not dep:
            return error("DEPARTMENT_NOT_FOUND")

        data = DepartmentResponse.from_orm(dep).model_dump()
        return success("DEPARTMENT_DETAILS", data)

    async def create_new_department(
        self,
        data: DepartmentCreate,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Create department."""
        dep = DepartmentCRUD.create_department(db, data)
        data = DepartmentResponse.from_orm(dep).model_dump()
        return success("DEPARTMENT_CREATED", data)

    async def update_department_route(
        self,
        department_id: int,
        data: DepartmentUpdate,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Update department."""
        dep = DepartmentCRUD.update_department(db, department_id, data)

        if not dep:
            return error("DEPARTMENT_NOT_FOUND")

        data = DepartmentResponse.from_orm(dep).model_dump()
        return success("DEPARTMENT_UPDATED", data)

    async def delete_department_route(
        self,
        department_id: int,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Delete department."""
        deleted = DepartmentCRUD.delete_department(db, department_id)

        if not deleted:
            return error("DEPARTMENT_NOT_FOUND")

        return success("DEPARTMENT_DELETED", {"department_id": department_id})


department_router: APIRouter = DepartmentRouter().router
