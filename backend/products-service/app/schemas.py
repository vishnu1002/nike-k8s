from typing import List

from pydantic import BaseModel, ConfigDict


class CategoryOut(BaseModel):
    id: int
    name: str
    product_count: int
    model_config = ConfigDict(from_attributes=True)


class ProductOut(BaseModel):
    id: int
    nike_id: str
    sku: str | None = None
    title: str
    subtitle: str | None = None
    price: float
    discounted_price: float
    discount: int
    image_url: str | None = None
    action_url: str | None = None
    aspect_ratio: float
    popularity: int
    is_featured: bool
    categories: List[CategoryOut] = []
    model_config = ConfigDict(from_attributes=True)


class ProductList(BaseModel):
    items: List[ProductOut]
    total: int
    page: int
    page_size: int
