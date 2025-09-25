from pydantic import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "BookReviewAPI"
    SECRET_KEY: str = "change-me-in-production"
    ACCESS_TOKEN_EXPIRE_SECONDS: int = 3600
    DATABASE_URL: str = "sqlite+aiosqlite:///./data/bookreview.db"
    # For production, set to postgresql://user:pass@host:5432/dbname

    class Config:
        env_file = ".env"

settings = Settings()
