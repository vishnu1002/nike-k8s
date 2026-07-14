from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict


class ShippingInfoBase(BaseModel):
    full_name: Optional[str] = None
    address_line1: Optional[str] = None
    address_line2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    country: Optional[str] = "India"
    phone: Optional[str] = None


class ShippingInfoOut(ShippingInfoBase):
    model_config = ConfigDict(from_attributes=True)


class UserProfileOut(BaseModel):
    id: int
    email: str
    full_name: Optional[str] = None
    created_at: datetime
    shipping: Optional[ShippingInfoOut] = None
    model_config = ConfigDict(from_attributes=True)


class ShippingInfoUpdate(ShippingInfoBase):
    pass


class ProductSummary(BaseModel):
    id: int
    title: str
    subtitle: Optional[str] = None
    price: float
    discounted_price: float
    discount: int
    image_url: Optional[str] = None
    action_url: Optional[str] = None


class FavoriteOut(BaseModel):
    id: int
    product_id: int
    product: Optional[ProductSummary] = None
    created_at: datetime
