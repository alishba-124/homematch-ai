# Architecture

## Overview

```
┌──────────────────┐         REST/JSON          ┌───────────────────┐
│   Next.js 15      │ ─────────────────────────▶ │     FastAPI        │
│   (App Router)    │ ◀───────────────────────── │                     │
│                   │                             │  ┌───────────────┐  │
│  Server Components│                             │  │ SQLAlchemy /   │  │
│  fetch listings    │                             │  │ SQLite         │  │
│  server-side       │                             │  └───────────────┘  │
│                   │                             │  ┌───────────────┐  │
│  Client islands:   │                             │  │ OpenAI GPT     │  │
│  search, favorites,│                             │  │ (with rule-    │  │
│  map, gallery       │                             │  │ based fallback)│  │
└──────────────────┘                             │  └───────────────┘  │
                                                    └───────────────────┘
```

## Frontend

- **Server Components** (`app/(main)/page.tsx`, `app/properties/[id]/page.tsx`)
  fetch data from the FastAPI backend at request time (`cache: "no-store"`),
  so listings and filters are always fresh and URLs are shareable/SEO-friendly.
- **Client component islands** handle anything interactive: the AI search box
  (`ai-search-section.tsx`), the favorite heart button, the filters bar (reads
  and writes URL search params), the image gallery, and the Leaflet map. This
  keeps most of the app server-rendered while isolating client-side state to
  where it's actually needed.
- **Favorites** are scoped to an anonymous per-browser id (a UUID generated
  once and stored in `localStorage`, sent as `X-Client-Id`) rather than a full
  auth system — appropriate for a demo/portfolio app, but modeled as a real
  REST resource so it would generalize cleanly to real accounts later.
- **Leaflet** only runs in the browser (it touches `window`/`document` at
  import time), so `property-map.tsx` is loaded through `next/dynamic` with
  `ssr: false` via a small client-component wrapper — a Server Component page
  can render that wrapper directly without ever executing Leaflet during SSR.
- The home page's `loading.tsx` skeleton lives inside an `(main)` route group
  specifically so it doesn't become the Suspense boundary for
  `/properties/[id]` too — a shared root `loading.tsx` would start streaming
  a `200` response before the property lookup's `notFound()` could run,
  which locks in the wrong HTTP status for missing listings.

## Backend

- **FastAPI** app (`backend/app/main.py`) with routers split by resource:
  `properties`, `favorites`, `ai_search`.
- **SQLite via SQLAlchemy** — zero setup, file-based, seeded automatically on
  startup if empty (`app/seed.py`), so the app works immediately after
  `pip install`.
- **Pydantic v2** schemas validate every request/response at the boundary.
- CORS is restricted to the configured frontend origin(s) via `FRONTEND_ORIGINS`.

## AI Search: GPT + graceful fallback

`services/ai_service.py` sends the user's query plus a condensed JSON list of
all properties to OpenAI (`gpt-4o-mini` by default, via `response_format:
json_object`) and asks it to return ranked matches with a 0–100 score and a
short explanation per property.

If `OPENAI_API_KEY` isn't set, or the OpenAI call fails for any reason
(network error, invalid key, malformed response), the app **automatically
falls back** to `services/matching.py` — a small, dependency-free rule-based
matcher that parses price, bedroom count, listing type (sale vs. rent),
property type, city, and amenity keywords out of the query with regex and
scores every property against them.

This means the app is fully functional and demoable out of the box, with no
API key required — a real OpenAI key just upgrades the quality/nuance of the
matching. The `used_ai` flag in the API response (and a small note in the UI)
always makes it transparent which path produced a given result.
