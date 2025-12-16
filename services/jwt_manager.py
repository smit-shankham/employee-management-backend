"""JWT generation and verification."""

from datetime import datetime, timedelta
from typing import Any, Dict, Optional

from jose import JWTError, jwt


SECRET_KEY: str = "123456789"
ALGORITHM: str = "HS256"

ACCESS_EXPIRE_MIN: int = 60 * 24
REFRESH_EXPIRE_DAYS: int = 7


class JWTManager:
    """JWT manager."""

    @staticmethod
    def create_access_token(
        data: Dict[str, Any],
    ) -> str:
        """Create access token."""
        payload = data.copy()
        payload["exp"] = datetime.utcnow() + timedelta(minutes=ACCESS_EXPIRE_MIN)
        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    @staticmethod
    def create_refresh_token(
        data: Dict[str, Any],
    ) -> str:
        """Create refresh token."""
        payload = data.copy()
        payload["exp"] = datetime.utcnow() + timedelta(days=REFRESH_EXPIRE_DAYS)
        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    @staticmethod
    def verify_token(
        token: str,
    ) -> Optional[Dict[str, Any]]:
        """Verify token."""
        try:
            return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        except JWTError:
            return None
