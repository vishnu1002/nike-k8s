"""Trim a raw Nike product blob down to only the fields our UI / services need.

Nike returns prices as integer rupees (e.g. 4695 == Rs.4,695, 15% off -> 3991),
so we keep them as-is (no division by 100).
"""

from typing import Any


def trim_product(raw: dict[str, Any]) -> dict[str, Any]:
    price = raw.get("price", 0) or 0
    discounted = raw.get("discountedPrice", price) or price
    tracking = raw.get("tracking_metadata", {}) or {}
    return {
        "nike_id": str(raw.get("id")),
        "sku": raw.get("sku"),
        "title": raw.get("title"),
        "subtitle": raw.get("subTitle"),
        "price": price,
        "discounted_price": discounted,
        "discount": raw.get("discount", 0) or 0,
        "image_url": raw.get("imageUrl"),
        "action_url": raw.get("actionUrl"),
        "aspect_ratio": raw.get("aspectRatio", 0.75) or 0.75,
        "popularity": tracking.get("popularity", 0) or 0,
        "is_out_of_stock": bool(raw.get("isOutOfStock", 0)),
        "category_ids": [
            int(c) for c in raw.get("categoryId", []) if str(c).isdigit()
        ],
        "sibling_colour_codes": raw.get("sibling_colour_codes", []) or [],
    }


def trim_response(payload: dict[str, Any]) -> dict[str, Any]:
    response = payload.get("response", payload)
    products = [trim_product(p) for p in response.get("products", [])]
    categories = [
        {
            "id": int(c["id"]),
            "name": c["name"],
            "product_count": c.get("productCount", 0),
        }
        for c in response.get("category_nav_filters", [])
        if str(c.get("id", "")).isdigit()
    ]
    return {
        "title": response.get("title"),
        "count": response.get("count"),
        "category_id": response.get("category_id"),
        "categories": categories,
        "products": products,
    }
