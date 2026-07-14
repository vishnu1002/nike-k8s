from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_prefix="AUTH_SERVICE_", extra="ignore"
    )

    service_name: str = "auth-service"
    host: str = "0.0.0.0"
    port: int = 8001

    # Database (sqlite by default; set DATABASE_URL for postgres in k8s)
    database_url: str = "sqlite:///./auth.db"

    # Auth
    jwt_secret: str = "change-me-in-production-please"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7

    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"


settings = Settings()
