from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import get_current_user_id
from app.database import get_db
from app.models import Favorite, ShippingInfo, UserProfile
from app.products_client import get_product
from app.schemas import (
    FavoriteOut,
    ShippingInfoOut,
    ShippingInfoUpdate,
    UserProfileOut,
)

router = APIRouter(prefix="/api/user", tags=["user"])


def _get_or_create_profile(db: Session, user_id: int, email: str | None = None):
    profile = db.get(UserProfile, user_id)
    if profile is None:
        profile = UserProfile(id=user_id, email=email or f"user-{user_id}@nike.local")
        db.add(profile)
        db.flush()
    return profile


@router.get("/profile", response_model=UserProfileOut)
def get_profile(
    user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)
):
    return _get_or_create_profile(db, user_id)


@router.get("/shipping", response_model=ShippingInfoOut | None)
def get_shipping(
    user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)
):
    _get_or_create_profile(db, user_id)
    return db.scalar(select(ShippingInfo).where(ShippingInfo.user_id == user_id))


@router.put("/shipping", response_model=ShippingInfoOut)
def upsert_shipping(
    payload: ShippingInfoUpdate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    _get_or_create_profile(db, user_id)
    shipping = db.scalar(select(ShippingInfo).where(ShippingInfo.user_id == user_id))
    if shipping is None:
        shipping = ShippingInfo(user_id=user_id)
        db.add(shipping)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(shipping, field, value)
    db.commit()
    db.refresh(shipping)
    return shipping


@router.get("/favorites", response_model=list[FavoriteOut])
def list_favorites(
    user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)
):
    _get_or_create_profile(db, user_id)
    favs = db.scalars(
        select(Favorite)
        .where(Favorite.user_id == user_id)
        .order_by(Favorite.created_at.desc())
    ).all()
    return [
        FavoriteOut(
            id=f.id,
            product_id=f.product_id,
            product=get_product(f.product_id),
            created_at=f.created_at,
        )
        for f in favs
    ]


@router.post("/favorites/{product_id}", response_model=FavoriteOut, status_code=201)
def add_favorite(
    product_id: int,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    _get_or_create_profile(db, user_id)
    existing = db.scalar(
        select(Favorite).where(
            Favorite.user_id == user_id, Favorite.product_id == product_id
        )
    )
    if existing:
        return FavoriteOut(
            id=existing.id,
            product_id=existing.product_id,
            product=get_product(existing.product_id),
            created_at=existing.created_at,
        )
    fav = Favorite(user_id=user_id, product_id=product_id)
    db.add(fav)
    db.commit()
    db.refresh(fav)
    return FavoriteOut(
        id=fav.id,
        product_id=fav.product_id,
        product=get_product(fav.product_id),
        created_at=fav.created_at,
    )


@router.delete("/favorites/{product_id}", status_code=204)
def remove_favorite(
    product_id: int,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    fav = db.scalar(
        select(Favorite).where(
            Favorite.user_id == user_id, Favorite.product_id == product_id
        )
    )
    if fav:
        db.delete(fav)
        db.commit()
