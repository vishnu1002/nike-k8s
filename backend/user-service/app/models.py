from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from app.database import Base


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class UserProfile(Base):
    """Local user profile mirror (auth-service owns credentials)."""

    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    shipping = relationship(
        "ShippingInfo",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )
    favorites = relationship(
        "Favorite", back_populates="user", cascade="all, delete-orphan"
    )


class ShippingInfo(Base):
    __tablename__ = "shipping_info"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(
        Integer, ForeignKey("user_profiles.id", ondelete="CASCADE"), unique=True
    )
    full_name = Column(String(255), nullable=True)
    address_line1 = Column(String(255), nullable=True)
    address_line2 = Column(String(255), nullable=True)
    city = Column(String(120), nullable=True)
    state = Column(String(120), nullable=True)
    postal_code = Column(String(20), nullable=True)
    country = Column(String(120), default="India")
    phone = Column(String(40), nullable=True)

    user = relationship("UserProfile", back_populates="shipping")


class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(
        Integer, ForeignKey("user_profiles.id", ondelete="CASCADE"), index=True
    )
    product_id = Column(Integer, index=True)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    user = relationship("UserProfile", back_populates="favorites")
