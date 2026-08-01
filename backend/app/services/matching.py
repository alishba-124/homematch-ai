"""Deterministic, dependency-free natural-language matcher.

Used whenever the OpenAI API is unavailable (no key configured, or the
request failed) so the AI Search feature still works out of the box.
"""

import re

from ..models import Property

_TAG_KEYWORDS = {
    "near-schools": ["school"],
    "downtown": ["downtown", "city center", "central"],
    "waterfront": ["waterfront", "beach", "ocean", "bay", "lake"],
    "pool": ["pool"],
    "garage": ["garage", "parking"],
    "pet-friendly": ["pet", "dog", "cat"],
    "near-transit": ["transit", "train", "subway", "metro", "bart", "bus"],
    "walkable": ["walkable", "walk score", "walking distance"],
    "quiet-street": ["quiet"],
    "gated-community": ["gated"],
    "newly-renovated": ["renovated", "updated", "modern", "new construction"],
    "backyard": ["backyard", "yard", "garden"],
}

_PROPERTY_TYPE_KEYWORDS = {
    "house": "House", "home": "House", "apartment": "Apartment", "apt": "Apartment",
    "condo": "Condo", "condominium": "Condo", "townhouse": "Townhouse",
    "villa": "Villa", "loft": "Loft", "studio": "Apartment",
}

_CITY_KEYWORDS = {
    "austin": "Austin", "seattle": "Seattle", "denver": "Denver", "miami": "Miami",
    "chicago": "Chicago", "san francisco": "San Francisco", "sf": "San Francisco",
    "indianapolis": "Indianapolis", "indy": "Indianapolis",
}

_WORD_NUMBERS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}

_RENT_KEYWORDS = ["rent", "renting", "lease", "leasing", "/mo", "per month", "monthly"]
_SALE_KEYWORDS = ["buy", "buying", "purchase", "for sale", " own ", "ownership"]


def _parse_price(q: str) -> float | None:
    # Both of these patterns capture exactly two groups: (amount, optional "k").
    m = re.search(r"\$\s?([\d,]+(?:\.\d+)?)\s?(k)?\b", q)
    if not m:
        m = re.search(
            r"(?:under|below|less than|up to|max(?:imum)?|budget of)\s+\$?\s?([\d,]+(?:\.\d+)?)\s?(k)?\b",
            q,
        )
    if m:
        value = float(m.group(1).replace(",", ""))
        return value * 1000 if m.group(2) == "k" else value

    # Bare "250k" with no $ sign or context word - "k" is part of the literal match.
    m = re.search(r"\b([\d,]+(?:\.\d+)?)\s?k\b", q)
    if m:
        return float(m.group(1).replace(",", "")) * 1000

    return None


def _parse_count(q: str, unit_pattern: str) -> int | float | None:
    m = re.search(rf"(\d+(?:\.\d+)?)\s*[- ]?\s*(?:{unit_pattern})", q)
    if m:
        return float(m.group(1)) if "." in m.group(1) else int(m.group(1))
    m = re.search(rf"\b({'|'.join(_WORD_NUMBERS)})\b\s*[- ]?\s*(?:{unit_pattern})", q)
    if m:
        return _WORD_NUMBERS[m.group(1)]
    return None


def _parse_listing_type(q: str) -> str | None:
    if any(k in q for k in _RENT_KEYWORDS):
        return "rent"
    if any(k in q for k in _SALE_KEYWORDS):
        return "sale"
    return None


def _parse_property_type(q: str) -> str | None:
    for kw, canonical in _PROPERTY_TYPE_KEYWORDS.items():
        if re.search(rf"\b{re.escape(kw)}\b", q):
            return canonical
    return None


def _parse_city(q: str) -> str | None:
    for kw, canonical in _CITY_KEYWORDS.items():
        if kw in q:
            return canonical
    return None


def _parse_tags(q: str) -> list[str]:
    found = []
    for tag, keywords in _TAG_KEYWORDS.items():
        if any(kw in q for kw in keywords):
            found.append(tag)
    return found


def rule_based_search(query: str, properties: list[Property], limit: int = 5) -> dict:
    q = query.lower()

    max_price = _parse_price(q)
    bedrooms = _parse_count(q, r"bed(?:room)?s?|br\b")
    bathrooms = _parse_count(q, r"bath(?:room)?s?|ba\b")
    listing_type = _parse_listing_type(q)
    if listing_type is None and max_price is not None:
        listing_type = "rent" if max_price < 10000 else "sale"
    property_type = _parse_property_type(q)
    city = _parse_city(q)
    tags = _parse_tags(q)

    scored: list[tuple[int, Property, str]] = []
    for p in properties:
        score = 0
        reasons: list[str] = []

        if max_price is not None:
            if p.price <= max_price:
                score += 35
                reasons.append(f"priced at ${p.price:,.0f}, within your ${max_price:,.0f} budget")
            elif p.price <= max_price * 1.1:
                score += 15
                reasons.append(f"priced at ${p.price:,.0f}, just above your ${max_price:,.0f} budget")
        else:
            score += 15

        if bedrooms is not None:
            if p.bedrooms >= bedrooms:
                score += 25
                reasons.append(f"has {p.bedrooms} bedroom{'s' if p.bedrooms != 1 else ''}")
        else:
            score += 10

        if bathrooms is not None and p.bathrooms >= bathrooms:
            score += 10

        if listing_type is not None:
            score += 10 if p.listing_type == listing_type else -15
        else:
            score += 5

        if property_type is not None and p.property_type == property_type:
            score += 10
            article = "an" if p.property_type[:1].lower() in "aeiou" else "a"
            reasons.append(f"is {article} {p.property_type.lower()}")

        if city is not None:
            if p.city.lower() == city.lower():
                score += 10
                reasons.append(f"located in {p.city}")
            else:
                score -= 10

        matched_tags = [t for t in tags if t in (p.tags or [])]
        if matched_tags:
            score += min(30, 12 * len(matched_tags))
            pretty = ", ".join(t.replace("-", " ") for t in matched_tags)
            reasons.append(f"matches your interest in {pretty}")

        score = max(0, min(100, score))
        explanation = (
            ("This property " + "; ".join(reasons) + ".")
            if reasons
            else "A general match based on availability."
        )
        scored.append((score, p, explanation))

    scored.sort(key=lambda row: row[0], reverse=True)
    top = scored[:limit]

    bits = []
    if max_price:
        bits.append(f"under ${max_price:,.0f}")
    if bedrooms:
        bits.append(f"{bedrooms}+ bed")
    if city:
        bits.append(f"in {city}")
    if tags:
        bits.append(", ".join(t.replace("-", " ") for t in tags))
    criteria_text = " · ".join(bits) if bits else "your search"
    summary = f"Found {len(top)} propert{'y' if len(top) == 1 else 'ies'} matching {criteria_text}."

    return {
        "parsed_criteria": {
            "max_price": max_price,
            "min_bedrooms": bedrooms,
            "min_bathrooms": bathrooms,
            "listing_type": listing_type,
            "property_type": property_type,
            "city": city,
            "keywords": tags,
        },
        "summary": summary,
        "results": [
            {"property_id": p.id, "match_score": score, "explanation": explanation}
            for score, p, explanation in top
        ],
    }
