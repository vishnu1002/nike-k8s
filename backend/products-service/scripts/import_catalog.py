"""Import the Nike catalog into products-service's own database.

Pulls the trimmed payload from the api-proxy-service (live Nike by default,
or the proxy's bundled sample when IMPORT_USE_SAMPLE=true) and upserts
products + categories.

Run:  uv run import-catalog
"""

import sys

import httpx
from sqlalchemy import select

from app.config import settings
from app.database import Base, SessionLocal, engine
from app.models import Category, Product


def _fetch_from_proxy() -> dict:
    url = f"{settings.proxy_base_url.rstrip('/')}/api/nike/products"
    params = {"use_sample": str(settings.import_use_sample).lower()}
    resp = httpx.get(url, params=params, timeout=60.0)
    resp.raise_for_status()
    return resp.json()


def import_catalog() -> int:
    Base.metadata.create_all(bind=engine)
    data = _fetch_from_proxy()

    db = SessionLocal()
    try:
        # Upsert categories.
        cat_map: dict[int, Category] = {}
        for c in data.get("categories", []):
            cid = int(c["id"])
            cat = db.scalar(select(Category).where(Category.id == cid))
            if cat is None:
                cat = Category(id=cid, name=c["name"], product_count=c.get("productCount", 0))
                db.add(cat)
                db.flush()
            else:
                cat.name = c["name"]
                cat.product_count = c.get("productCount", cat.product_count)
            cat_map[cid] = cat

        count = 0
        for raw in data.get("products", []):
            nike_id = str(raw["nike_id"])
            product = db.scalar(select(Product).where(Product.nike_id == nike_id))
            if product is None:
                product = Product(nike_id=nike_id)
                db.add(product)
            product.sku = raw.get("sku")
            product.title = raw.get("title")
            product.subtitle = raw.get("subtitle")
            product.price = raw.get("price", 0)
            product.discounted_price = raw.get("discounted_price", raw.get("price", 0))
            product.discount = raw.get("discount", 0)
            product.image_url = raw.get("image_url")
            product.action_url = raw.get("action_url")
            product.aspect_ratio = raw.get("aspect_ratio", 0.75)
            product.popularity = raw.get("popularity", 0)
            product.categories = [
                cat_map[int(c)] for c in raw.get("category_ids", []) if int(c) in cat_map
            ]
            count += 1

        # Feature the 8 most popular for the landing page.
        for p in db.query(Product).order_by(Product.popularity.desc()).limit(8).all():
            p.is_featured = True
        db.commit()
        return count
    finally:
        db.close()


def main() -> None:
    try:
        n = import_catalog()
    except Exception as exc:  # noqa: BLE001
        print(f"Import failed: {exc}", file=sys.stderr)
        sys.exit(1)
    print(f"Imported/updated {n} products from {settings.proxy_base_url}")


if __name__ == "__main__":
    main()
