from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_prefix="USER_SERVICE_", extra="ignore"
    )

    service_name: str = "user-service"
    host: str = "0.0.0.0"
    port: int = 8003

    database_url: str = "sqlite:///./user.db"

    # Shared JWT secret (must match auth-service in a real deployment).
    jwt_secret: str = "change-me-in-production-please"
    jwt_algorithm: str = "HS256"

    # Used to resolve product details for favorites.
    products_base_url: str = "http://localhost:8002"

    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"


settings = Settings()
