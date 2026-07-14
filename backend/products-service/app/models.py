from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Table,
    Text,
)
from sqlalchemy.orm import relationship

from app.database import Base

product_categories = Table(
    "product_categories",
    Base.metadata,
    Column(
        "product_id",
        Integer,
        ForeignKey("products.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "category_id",
        Integer,
        ForeignKey("categories.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    product_count = Column(Integer, default=0)

    products = relationship(
        "Product", secondary=product_categories, back_populates="categories"
    )


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    nike_id = Column(String(64), unique=True, index=True, nullable=False)
    sku = Column(String(64), index=True, nullable=True)
    title = Column(String(512), nullable=False, index=True)
    subtitle = Column(String(512), nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    discounted_price = Column(Numeric(10, 2), nullable=False)
    discount = Column(Integer, default=0)
    image_url = Column(Text, nullable=True)
    action_url = Column(Text, nullable=True)
    aspect_ratio = Column(Numeric(5, 2), default=0.75)
    popularity = Column(Integer, default=0)
    is_featured = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    categories = relationship(
        "Category", secondary=product_categories, back_populates="products"
    )
