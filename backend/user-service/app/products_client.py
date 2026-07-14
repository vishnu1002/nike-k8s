"""Resolve product details from the products-service for favorites."""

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
        data = resp.json()
        return ProductSummary(**data)
    except Exception:  # noqa: BLE001 - favorites still work if product lookup fails
        return None
