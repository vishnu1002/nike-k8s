import httpx

from app.config import settings
from app.schemas import ProductSummary


def get_product(product_id: int) -> ProductSummary | None:
    try:
        resp = httpx.get(
            f"{settings.products_base_url.rstrip('/')}/api/products/{product_id}",
            timeout=5.0,
        )
        resp.raise_for_status()
        return ProductSummary(**resp.json())
    except Exception:  # noqa: BLE001
        return None
