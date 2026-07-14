from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_prefix="CART_SERVICE_", extra="ignore"
    )

    service_name: str = "cart-service"
    host: str = "0.0.0.0"
    port: int = 8004

    database_url: str = "sqlite:///./cart.db"

    jwt_secret: str = "change-me-in-production-please"
    jwt_algorithm: str = "HS256"

    products_base_url: str = "http://localhost:8002"

    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"


settings = Settings()
