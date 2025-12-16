"""Project routes."""

from typing import Any, Dict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.database import get_db
from backend.router.project.projects_crud import ProjectCRUD
from backend.schemas.schemas import ProjectCreate, ProjectUpdate, ProjectResponse
from backend.services.auth_service import AuthService
from backend.utils.helper import success, error


class ProjectRouter:
    """Project routes."""

    def __init__(self) -> None:
        self.router: APIRouter = APIRouter(
            prefix="/projects",
            tags=["Projects"],
        )

        self.router.get("")(self.list_projects)
        self.router.get("/{project_id}")(self.get_project)
        self.router.post("")(self.create_new_project)
        self.router.put("/{project_id}")(self.update_project_route)
        self.router.delete("/{project_id}")(self.delete_project_route)

    async def list_projects(
        self,
        skip: int = 0,
        limit: int = 10,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """List projects."""
        projects = ProjectCRUD.get_all_projects(db, skip, limit)
        data = [ProjectResponse.from_orm(p).model_dump() for p in projects]
        return success("PROJECT_LIST", data)

    async def get_project(
        self,
        project_id: int,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Get project."""
        proj = ProjectCRUD.get_project_by_id(db, project_id)

        if not proj:
            return error("PROJECT_NOT_FOUND")

        data = ProjectResponse.from_orm(proj).model_dump()
        return success("PROJECT_DETAILS", data)

    async def create_new_project(
        self,
        data: ProjectCreate,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Create project."""
        proj = ProjectCRUD.create_project(db, data)
        data = ProjectResponse.from_orm(proj).model_dump()
        return success("PROJECT_CREATED", data)

    async def update_project_route(
        self,
        project_id: int,
        data: ProjectUpdate,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Update project."""
        proj = ProjectCRUD.update_project(db, project_id, data)

        if not proj:
            return error("PROJECT_NOT_FOUND")

        data = ProjectResponse.from_orm(proj).model_dump()
        return success("PROJECT_UPDATED", data)

    async def delete_project_route(
        self,
        project_id: int,
        db: Session = Depends(get_db),
        current_user: Any = Depends(AuthService.get_current_user),
    ) -> Dict[str, Any]:
        """Delete project."""
        deleted = ProjectCRUD.delete_project(db, project_id)

        if not deleted:
            return error("PROJECT_NOT_FOUND")

        return success("PROJECT_DELETED", {"project_id": project_id})


project_router: APIRouter = ProjectRouter().router
