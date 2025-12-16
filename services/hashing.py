"""Password hashing utilities."""

from passlib.context import CryptContext


class HashingService:
    """Password hashing service."""

    pwd_context: CryptContext = CryptContext(
        schemes=["bcrypt"],
        deprecated="auto",
    )

    @classmethod
    def hash(
        cls,
        password: str,
    ) -> str:
        """Hash password."""
        return cls.pwd_context.hash(password)

    @classmethod
    def verify(
        cls,
        plain: str,
        hashed: str,
    ) -> bool:
        """Verify password."""
        return cls.pwd_context.verify(plain, hashed)
