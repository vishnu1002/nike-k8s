from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_prefix="PRODUCTS_SERVICE_", extra="ignore"
    )

    service_name: str = "products-service"
    host: str = "0.0.0.0"
    port: int = 8002

    database_url: str = "sqlite:///./products.db"

    # Where to pull the catalog from (the api-proxy-service).
    proxy_base_url: str = "http://localhost:8000"
    # If true, import from the proxy's bundled sample instead of live Nike.
    import_use_sample: bool = False

    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"


settings = Settings()
