from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_optional_client_id
from ..models import Favorite, Property
from ..schemas import AIMatch, AISearchRequest, AISearchResponse, PropertyOut
from ..services.ai_service import get_recommendations

router = APIRouter(prefix="/api/ai-search", tags=["ai-search"])


@router.post("", response_model=AISearchResponse)
def ai_search_endpoint(
    payload: AISearchRequest,
    db: Session = Depends(get_db),
    client_id: str | None = Depends(get_optional_client_id),
):
    properties = db.scalars(select(Property)).all()
    by_id = {p.id: p for p in properties}

    data, used_ai = get_recommendations(payload.query, properties, payload.limit)

    favorited: set[int] = set()
    if client_id:
        favorited = set(
            db.scalars(select(Favorite.property_id).where(Favorite.client_id == client_id)).all()
        )

    matches: list[AIMatch] = []
    for r in data.get("results", []):
        prop = by_id.get(r.get("property_id"))
        if not prop:
            continue
        out = PropertyOut.model_validate(prop)
        out.is_favorite = prop.id in favorited
        score = max(0, min(100, int(r.get("match_score", 0))))
        matches.append(AIMatch(property=out, match_score=score, explanation=r.get("explanation") or ""))

    return AISearchResponse(
        query=payload.query,
        summary=data.get("summary", ""),
        used_ai=used_ai,
        parsed_criteria=data.get("parsed_criteria", {}),
        results=matches,
    )
