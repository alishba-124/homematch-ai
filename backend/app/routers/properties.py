from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_optional_client_id
from ..models import Favorite, Property
from ..schemas import PropertyListResponse, PropertyOut

router = APIRouter(prefix="/api/properties", tags=["properties"])


def _favorited_ids(db: Session, client_id: str | None) -> set[int]:
    if not client_id:
        return set()
    rows = db.scalars(select(Favorite.property_id).where(Favorite.client_id == client_id)).all()
    return set(rows)


@router.get("", response_model=PropertyListResponse)
def list_properties(
    db: Session = Depends(get_db),
    client_id: str | None = Depends(get_optional_client_id),
    search: str | None = Query(default=None, description="Free-text search over title/description/location"),
    listing_type: str | None = Query(default=None, pattern="^(sale|rent)$"),
    property_type: str | None = None,
    city: str | None = None,
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    bedrooms: int | None = Query(default=None, ge=0),
    tag: str | None = None,
    sort: str | None = Query(default=None, pattern="^(price_asc|price_desc|newest)$"),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=12, ge=1, le=100),
):
    stmt = select(Property)

    if search:
        like = f"%{search.lower()}%"
        stmt = stmt.where(
            or_(
                func.lower(Property.title).like(like),
                func.lower(Property.description).like(like),
                func.lower(Property.location).like(like),
                func.lower(Property.city).like(like),
            )
        )
    if listing_type:
        stmt = stmt.where(Property.listing_type == listing_type)
    if property_type:
        stmt = stmt.where(Property.property_type == property_type)
    if city:
        stmt = stmt.where(Property.city.ilike(city))
    if min_price is not None:
        stmt = stmt.where(Property.price >= min_price)
    if max_price is not None:
        stmt = stmt.where(Property.price <= max_price)
    if bedrooms is not None:
        stmt = stmt.where(Property.bedrooms >= bedrooms)
    if tag:
        # SQLite JSON column stored as text; simple substring match is sufficient here.
        stmt = stmt.where(Property.tags.like(f'%"{tag}"%'))

    total = db.scalar(select(func.count()).select_from(stmt.subquery()))

    if sort == "price_asc":
        stmt = stmt.order_by(Property.price.asc())
    elif sort == "price_desc":
        stmt = stmt.order_by(Property.price.desc())
    else:
        stmt = stmt.order_by(Property.created_at.desc())

    stmt = stmt.offset((page - 1) * page_size).limit(page_size)
    properties = db.scalars(stmt).all()

    favorited = _favorited_ids(db, client_id)
    items = []
    for p in properties:
        out = PropertyOut.model_validate(p)
        out.is_favorite = p.id in favorited
        items.append(out)

    return PropertyListResponse(total=total, items=items)


@router.get("/meta/filters")
def get_filter_options(db: Session = Depends(get_db)):
    """Distinct values used to populate filter dropdowns on the frontend."""
    cities = sorted({c for (c,) in db.query(Property.city).distinct()})
    property_types = sorted({t for (t,) in db.query(Property.property_type).distinct()})
    prices = [p for (p,) in db.query(Property.price).all()]
    return {
        "cities": cities,
        "property_types": property_types,
        "min_price": min(prices) if prices else 0,
        "max_price": max(prices) if prices else 0,
    }


@router.get("/{property_id}", response_model=PropertyOut)
def get_property(
    property_id: int,
    db: Session = Depends(get_db),
    client_id: str | None = Depends(get_optional_client_id),
):
    prop = db.get(Property, property_id)
    if not prop:
        raise HTTPException(status_code=404, detail="Property not found")

    out = PropertyOut.model_validate(prop)
    out.is_favorite = property_id in _favorited_ids(db, client_id)
    return out
