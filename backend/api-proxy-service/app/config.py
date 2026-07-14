from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_prefix="API_PROXY_SERVICE_", extra="ignore"
    )

    service_name: str = "api-proxy-service"
    host: str = "0.0.0.0"
    port: int = 8000

    # Live Nike catalog API (India men's shoes category).
    nike_api_base: str = (
        "https://www.nike.in/rest/appapi/V2/categories/products"
    )
    nike_category_id: str = "92564"
    nike_page_size: int = 36

    # CORS (comma separated list of allowed origins)
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"


settings = Settings()
