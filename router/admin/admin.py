"""
CRUD operations for Admin (Class Based).
"""

from typing import Optional

from sqlalchemy.orm import Session

from backend.models.admin import Admin
from backend.services.hashing import HashingService


class AdminCRUD:
    """Admin database operations."""

    @staticmethod
    def get_admin_by_email(
        db: Session,
        email: str
    ) -> Optional[Admin]:
        """Get admin by email."""
        return db.query(Admin).filter(Admin.email == email).first()

    @staticmethod
    def create_admin(
        db: Session,
        email: str,
        password: str
    ) -> Admin:
        """Create admin."""
        admin: Admin = Admin(
            email=email,
            password=HashingService.hash(password)
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)
        return admin
