from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from app.client import fetch_nike_page
from app.config import settings

app = FastAPI(title="API Proxy Service", version="0.1.0")

origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["meta"])
def health():
    return {"status": "ok", "service": settings.service_name}


@app.get("/api/nike/products", tags=["nike"])
async def nike_products(page: int = Query(1, ge=1)):
    """Return a trimmed Nike catalog page fetched live from the Nike API."""
    try:
        return await fetch_nike_page(page)
    except Exception as exc:  # noqa: BLE001 - surface upstream failures clearly
        raise HTTPException(status_code=502, detail=f"Nike API error: {exc}")


@app.get("/api/nike/categories", tags=["nike"])
async def nike_categories():
    """Return just the category navigation (sub-categories of men's shoes)."""
    data = await fetch_nike_page(page=1)
    return {"categories": data.get("categories", [])}
