"""Authentication routes."""

from typing import Any, Dict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.schemas.schemas import AdminLogin, AdminCreate
from backend.database.database import get_db
from backend.router.admin.admin import AdminCRUD
from backend.services.hashing import HashingService
from backend.services.jwt_manager import JWTManager


class AuthRouter:
    """Auth routes."""

    def __init__(self) -> None:
        self.router: APIRouter = APIRouter(prefix="/auth", tags=["Authentication"])
        self.router.post("/register")(self.register)
        self.router.post("/login")(self.login)

    async def register(
        self,
        data: AdminCreate,
        db: Session = Depends(get_db)
    ) -> Dict[str, Any]:
        """Register admin."""
        if AdminCRUD.get_admin_by_email(db, data.email):
            return {"status": "error", "message": "Admin already exists"}

        admin = AdminCRUD.create_admin(db, data.email, data.password)
        token: str = JWTManager.create_access_token({"sub": admin.email})

        return {
            "status": "success",
            "data": {"access_token": token}
        }

    async def login(
        self,
        data: AdminLogin,
        db: Session = Depends(get_db)
    ) -> Dict[str, Any]:
        """Login admin."""
        admin = AdminCRUD.get_admin_by_email(db, data.email)

        if not admin or not HashingService.verify(data.password, admin.password):
            return {"status": "error", "message": "Invalid credentials"}

        token: str = JWTManager.create_access_token({"sub": admin.email})

        return {
            "status": "success",
            "data": {"access_token": token}
        }


auth_router: APIRouter = AuthRouter().router
