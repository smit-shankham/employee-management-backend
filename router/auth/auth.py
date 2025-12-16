"""Auth routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.database.database import get_db
from backend.schemas.schemas import AdminCreate, AdminLogin, TokenResponse
from backend.models.admin import Admin
from backend.services.auth_service import AuthService
from backend.services.hashing import HashingService
from backend.services.jwt_manager import JWTManager

__all__ = (
    "AuthService",
    "HashingService",
    "JWTManager",
)
