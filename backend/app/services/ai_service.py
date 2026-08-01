"""OpenAI-backed property matching, with an automatic rule-based fallback.

If OPENAI_API_KEY isn't set (or the call fails for any reason), the app
still works end-to-end using the deterministic matcher in `matching.py`.
"""

import json
import logging
import os

from ..models import Property
from .matching import rule_based_search

logger = logging.getLogger("homematch.ai")

OPENAI_MODEL = os.getenv("OPENAI_MODEL") or "gpt-4o-mini"

SYSTEM_PROMPT = """You are HomeMatch AI, a real-estate matching assistant.
You are given a user's natural-language housing request and a JSON array of
candidate properties (each with an "id"). Select the best-matching properties,
most relevant first, score each from 0-100 on how well it fits the request, and
give a short 1-2 sentence explanation that references specific attributes that
matched (price, bedrooms, location, tags, etc). Only include properties that
reasonably fit - it is fine to return fewer than the requested limit if few
good matches exist. Respond with ONLY a JSON object of this exact shape:
{
  "parsed_criteria": {"max_price": number|null, "min_bedrooms": number|null, "listing_type": "sale"|"rent"|null, "keywords": string[]},
  "summary": "one sentence overview of what was found",
  "results": [{"property_id": number, "match_score": number, "explanation": string}]
}"""


def _condensed(properties: list[Property]) -> list[dict]:
    return [
        {
            "id": p.id,
            "title": p.title,
            "listing_type": p.listing_type,
            "price": p.price,
            "property_type": p.property_type,
            "bedrooms": p.bedrooms,
            "bathrooms": p.bathrooms,
            "area_sqft": p.area_sqft,
            "city": p.city,
            "location": p.location,
            "tags": p.tags,
        }
        for p in properties
    ]


def _openai_search(query: str, properties: list[Property], limit: int) -> dict | None:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None

    try:
        from openai import OpenAI
    except ImportError:
        logger.warning("openai package not installed; using rule-based search.")
        return None

    try:
        client = OpenAI(api_key=api_key)
        user_content = json.dumps(
            {"request": query, "limit": limit, "candidates": _condensed(properties)}
        )
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
            response_format={"type": "json_object"},
            temperature=0.3,
            max_tokens=1000,
        )
        data = json.loads(response.choices[0].message.content)
        if not isinstance(data.get("results"), list):
            raise ValueError("AI response missing a 'results' list")
        return data
    except Exception:
        logger.exception("OpenAI search failed; falling back to rule-based search.")
        return None


def get_recommendations(query: str, properties: list[Property], limit: int) -> tuple[dict, bool]:
    """Returns (data, used_ai). Always succeeds - falls back to rule-based matching."""
    data = _openai_search(query, properties, limit)
    if data is not None:
        return data, True
    return rule_based_search(query, properties, limit), False
