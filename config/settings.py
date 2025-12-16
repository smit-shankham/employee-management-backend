"""
Application configuration loaded from environment variables.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # JWT settings
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24     # 24 hours
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7             # 1 week

    class Config:
        env_file = ".env"
        extra = "ignore"   # Ignore unused env variables


settings = Settings()
