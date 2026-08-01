from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class PropertyBase(BaseModel):
    title: str
    description: str
    listing_type: Literal["sale", "rent"]
    price: float
    property_type: str
    bedrooms: int
    bathrooms: float
    area_sqft: int
    year_built: int
    address: str
    location: str
    city: str
    state: str
    zip_code: str
    lat: float
    lng: float
    image_url: str
    images: list[str]
    tags: list[str]


class PropertyOut(PropertyBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    is_favorite: bool = False


class PropertyListResponse(BaseModel):
    total: int
    items: list[PropertyOut]


class PropertyFilters(BaseModel):
    """Query params accepted by GET /api/properties."""

    search: Optional[str] = None
    listing_type: Optional[Literal["sale", "rent"]] = None
    property_type: Optional[str] = None
    city: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    bedrooms: Optional[int] = None
    tag: Optional[str] = None
    sort: Optional[Literal["price_asc", "price_desc", "newest"]] = None
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=12, ge=1, le=100)


class FavoriteCreate(BaseModel):
    property_id: int


class FavoriteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    property_id: int
    created_at: datetime


class AISearchRequest(BaseModel):
    query: str = Field(min_length=3, max_length=500)
    limit: int = Field(default=5, ge=1, le=10)


class AIMatch(BaseModel):
    property: PropertyOut
    match_score: int = Field(ge=0, le=100)
    explanation: str


class AISearchResponse(BaseModel):
    query: str
    summary: str
    used_ai: bool
    parsed_criteria: dict
    results: list[AIMatch]
