"""Project CRUD operations."""

from typing import List, Optional

from sqlalchemy.orm import Session

from backend.models.project import Project
from backend.schemas.schemas import ProjectCreate, ProjectUpdate


class ProjectCRUD:
    """Project database operations."""

    @staticmethod
    def get_all_projects(
        db: Session,
        skip: int = 0,
        limit: int = 10,
    ) -> List[Project]:
        """Get all projects."""
        return db.query(Project).offset(skip).limit(limit).all()

    @staticmethod
    def get_project_by_id(
        db: Session,
        project_id: int,
    ) -> Optional[Project]:
        """Get project by id."""
        return db.query(Project).filter(Project.id == project_id).first()

    @staticmethod
    def create_project(
        db: Session,
        data: ProjectCreate,
    ) -> Project:
        """Create project."""
        proj: Project = Project(**data.model_dump())
        db.add(proj)
        db.commit()
        db.refresh(proj)
        return proj

    @staticmethod
    def update_project(
        db: Session,
        project_id: int,
        data: ProjectUpdate,
    ) -> Optional[Project]:
        """Update project."""
        proj = ProjectCRUD.get_project_by_id(db, project_id)
        if not proj:
            return None

        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(proj, key, value)

        db.commit()
        db.refresh(proj)
        return proj

    @staticmethod
    def delete_project(
        db: Session,
        project_id: int,
    ) -> bool:
        """Delete project."""
        proj = ProjectCRUD.get_project_by_id(db, project_id)
        if not proj:
            return False

        db.delete(proj)
        db.commit()
        return True
