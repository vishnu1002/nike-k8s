from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import get_current_user_id
from app.database import get_db
from app.models import CartItem
from app.products_client import get_product
from app.schemas import CartAddRequest, CartItemOut, CartOut, CartUpdateRequest

router = APIRouter(prefix="/api/cart", tags=["cart"])


def _build_cart(db: Session, user_id: int) -> CartOut:
    items = db.scalars(select(CartItem).where(CartItem.user_id == user_id)).all()
    out_items = []
    total_items = 0
    subtotal = 0.0
    for item in items:
        product = get_product(item.product_id)
        price = product.discounted_price if product else 0.0
        line_total = round(price * item.quantity, 2)
        out_items.append(
            CartItemOut(
                id=item.id,
                product_id=item.product_id,
                product=product,
                quantity=item.quantity,
                size=item.size,
                line_total=line_total,
            )
        )
        total_items += item.quantity
        subtotal += line_total
    return CartOut(items=out_items, total_items=total_items, subtotal=round(subtotal, 2))


@router.get("", response_model=CartOut)
def view_cart(
    user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)
):
    return _build_cart(db, user_id)


@router.post("", response_model=CartOut)
def add_to_cart(
    payload: CartAddRequest,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    if not get_product(payload.product_id):
        raise HTTPException(status_code=404, detail="Product not found")
    existing = db.scalar(
        select(CartItem).where(
            CartItem.user_id == user_id,
            CartItem.product_id == payload.product_id,
            CartItem.size == payload.size,
        )
    )
    if existing:
        existing.quantity += payload.quantity
    else:
        db.add(
            CartItem(
                user_id=user_id,
                product_id=payload.product_id,
                quantity=payload.quantity,
                size=payload.size,
            )
        )
    db.commit()
    return _build_cart(db, user_id)


@router.put("/{item_id}", response_model=CartOut)
def update_cart_item(
    item_id: int,
    payload: CartUpdateRequest,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    item = db.get(CartItem, item_id)
    if not item or item.user_id != user_id:
        raise HTTPException(status_code=404, detail="Cart item not found")
    if payload.quantity <= 0:
        db.delete(item)
    else:
        item.quantity = payload.quantity
        item.size = payload.size
    db.commit()
    return _build_cart(db, user_id)


@router.delete("/{item_id}", response_model=CartOut)
def remove_from_cart(
    item_id: int,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    item = db.get(CartItem, item_id)
    if not item or item.user_id != user_id:
        raise HTTPException(status_code=404, detail="Cart item not found")
    db.delete(item)
    db.commit()
    return _build_cart(db, user_id)


@router.delete("", response_model=CartOut)
def clear_cart(
    user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)
):
    for item in db.scalars(select(CartItem).where(CartItem.user_id == user_id)).all():
        db.delete(item)
    db.commit()
    return _build_cart(db, user_id)
