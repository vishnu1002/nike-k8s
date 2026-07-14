from typing import Optional

from pydantic import BaseModel


class CartAddRequest(BaseModel):
    product_id: int
    quantity: int = 1
    size: Optional[str] = None


class CartUpdateRequest(BaseModel):
    quantity: int
    size: Optional[str] = None


class ProductSummary(BaseModel):
    id: int
    title: str
    subtitle: Optional[str] = None
    price: float
    discounted_price: float
    discount: int
    image_url: Optional[str] = None
    action_url: Optional[str] = None


class CartItemOut(BaseModel):
    id: int
    product_id: int
    product: Optional[ProductSummary] = None
    quantity: int
    size: Optional[str] = None
    line_total: float


class CartOut(BaseModel):
    items: list[CartItemOut]
    total_items: int
    subtotal: float
