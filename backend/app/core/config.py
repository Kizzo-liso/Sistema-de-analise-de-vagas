import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/dbname")
    secret_key: str = os.getenv("SECRET_KEY", "your_secret_key")
    algorithm: str = os.getenv("ALGORITHM", "HS256")
    access_token_expires_minutes: int = os.getenv("ACCESS_TOKEN_EXPIRES_MINUTES", 30)

settings = Settings()