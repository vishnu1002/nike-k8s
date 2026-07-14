from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category, Product
from app.schemas import CategoryOut, ProductList, ProductOut

router = APIRouter(prefix="/api/products", tags=["products"])


@router.get("/categories", response_model=list[CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return db.scalars(select(Category).order_by(Category.name)).all()


@router.get("/featured", response_model=list[ProductOut])
def featured(limit: int = Query(8, ge=1, le=50), db: Session = Depends(get_db)):
    return db.scalars(
        select(Product)
        .where(Product.is_featured.is_(True))
        .order_by(Product.popularity.desc())
        .limit(limit)
    ).all()


@router.get("", response_model=ProductList)
def search_products(
    q: str | None = Query(None, description="Search title or subtitle"),
    category_id: int | None = Query(None),
    min_price: float | None = Query(None, ge=0),
    max_price: float | None = Query(None, ge=0),
    sort: str = Query("popularity", pattern="^(popularity|price_asc|price_desc|newest)$"),
    page: int = Query(1, ge=1),
    page_size: int = Query(24, ge=1, le=100),
    db: Session = Depends(get_db),
):
    stmt = select(Product)
    if q:
        like = f"%{q}%"
        stmt = stmt.where(or_(Product.title.ilike(like), Product.subtitle.ilike(like)))
    if category_id:
        stmt = stmt.join(Product.categories).where(Category.id == category_id)
    if min_price is not None:
        stmt = stmt.where(Product.discounted_price >= min_price)
    if max_price is not None:
        stmt = stmt.where(Product.discounted_price <= max_price)

    total = len(db.scalars(stmt).all())

    if sort == "price_asc":
        stmt = stmt.order_by(Product.discounted_price.asc())
    elif sort == "price_desc":
        stmt = stmt.order_by(Product.discounted_price.desc())
    elif sort == "newest":
        stmt = stmt.order_by(Product.created_at.desc())
    else:
        stmt = stmt.order_by(Product.popularity.desc())

    items = db.scalars(stmt.limit(page_size).offset((page - 1) * page_size)).all()
    return ProductList(items=items, total=total, page=page, page_size=page_size)


@router.get("/{product_id}", response_model=ProductOut)
def product_detail(product_id: int, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
