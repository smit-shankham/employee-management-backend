"""Authentication service."""

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from backend.database.database import get_db
from backend.models.admin import Admin
from backend.services.jwt_manager import JWTManager


security = HTTPBearer(auto_error=True)


class AuthService:
    """Authentication service."""

    @staticmethod
    def authenticate_token(
        token: str,
        db: Session,
    ) -> Admin:
        """Authenticate token."""
        payload = JWTManager.verify_token(token)
        if not payload:
            raise HTTPException(status_code=401, detail="Invalid or expired token")

        email = payload.get("sub")
        if not email:
            raise HTTPException(status_code=401, detail="Invalid token payload")

        user = db.query(Admin).filter(Admin.email == email).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")

        return user

    @staticmethod
    def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(security),
        db: Session = Depends(get_db),
    ) -> Admin:
        """Get current user."""
        if credentials is None:
            raise HTTPException(status_code=401, detail="No credentials received")

        token: str = credentials.credentials
        payload = JWTManager.verify_token(token)

        if not payload:
            raise HTTPException(status_code=401, detail="Invalid or expired token")

        email = payload.get("sub")
        if not email:
            raise HTTPException(status_code=401, detail="Invalid token payload")

        user = db.query(Admin).filter(Admin.email == email).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")

        return user
