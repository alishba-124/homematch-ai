from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_client_id
from ..models import Favorite, Property
from ..schemas import FavoriteCreate, PropertyOut

router = APIRouter(prefix="/api/favorites", tags=["favorites"])


@router.get("", response_model=list[PropertyOut])
def list_favorites(db: Session = Depends(get_db), client_id: str = Depends(get_client_id)):
    stmt = (
        select(Property)
        .join(Favorite, Favorite.property_id == Property.id)
        .where(Favorite.client_id == client_id)
        .order_by(Favorite.created_at.desc())
    )
    properties = db.scalars(stmt).all()
    results = []
    for p in properties:
        out = PropertyOut.model_validate(p)
        out.is_favorite = True
        results.append(out)
    return results


@router.post("", response_model=PropertyOut, status_code=status.HTTP_201_CREATED)
def add_favorite(
    payload: FavoriteCreate,
    db: Session = Depends(get_db),
    client_id: str = Depends(get_client_id),
):
    prop = db.get(Property, payload.property_id)
    if not prop:
        raise HTTPException(status_code=404, detail="Property not found")

    existing = db.scalar(
        select(Favorite).where(
            Favorite.client_id == client_id, Favorite.property_id == payload.property_id
        )
    )
    if not existing:
        db.add(Favorite(client_id=client_id, property_id=payload.property_id))
        db.commit()

    out = PropertyOut.model_validate(prop)
    out.is_favorite = True
    return out


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_favorite(
    property_id: int,
    db: Session = Depends(get_db),
    client_id: str = Depends(get_client_id),
):
    favorite = db.scalar(
        select(Favorite).where(Favorite.client_id == client_id, Favorite.property_id == property_id)
    )
    if favorite:
        db.delete(favorite)
        db.commit()
    return None
