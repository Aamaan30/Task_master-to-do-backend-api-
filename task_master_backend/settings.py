from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List

class Settings(BaseSettings):
    app_name: str = "Task Master Backend"
    cors_origins: List[str] = ["*"]

    # Default to local SQLite (async)
    database_url: str = "sqlite+aiosqlite:///./task_master.db"

    # JWT
    jwt_secret_key: str = Field(default="CHANGE_ME_SUPER_SECRET", env="JWT_SECRET_KEY")
    jwt_algorithm: str = "HS256"
    access_token_expires_minutes: int = 15
    refresh_token_expires_days: int = 7

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
