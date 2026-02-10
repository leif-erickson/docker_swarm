from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # App
    PROJECT_NAME: str = "Swarm FastAPI Boilerplate"
    API_V1_STR: str = "/api/v1"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str = "postgresql://appuser:SuperSecure123changeMe@postgres:5432/appdb"

    # Redis
    REDIS_URL: str = "redis://:redisVerySecure2025!!@redis:6379/0"

    # Security / JWT (optional – add later if needed)
    SECRET_KEY: str = "change-this-in-production-very-long-random-string-2025"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()