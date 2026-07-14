import httpx

from app.config import settings
from app.nike import trim_response


async def fetch_nike_page(page: int = 1) -> dict:
    """Fetch one page of the live Nike catalog and return the trimmed payload."""
    params = {
        "PageSize": settings.nike_page_size,
        "filter_format": "v2",
        "apiVersion": "6",
        "currency": "INR",
        "country_code": "IN",
        "deviceType": "WEBSITE",
        "sort": "popularity",
        "device_os": "desktop",
        "categoryId": settings.nike_category_id,
        "currentPage": page,
    }
    async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
        resp = await client.get(settings.nike_api_base, params=params)
        resp.raise_for_status()
        return trim_response(resp.json())
