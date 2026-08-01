<div align="center">

# 🏡 HomeMatch AI

**Find your next home, smarter.**

Browse real-estate listings, or just describe what you want in plain English —
HomeMatch AI recommends the best-matching properties, scores each one, and
explains why.

![Next.js](https://img.shields.io/badge/Next.js-15-black?logo=next.js&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?logo=typescript&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-lightgrey?logo=sqlite&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT-black?logo=openai&logoColor=white)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

</div>

---

## Overview

HomeMatch AI is a small, full-stack real-estate portfolio project. Users can
browse a catalog of listings the normal way (filter by price, city, bedrooms,
listing type) — or type something like:

> *"I need a 2-bedroom apartment under $1500 near downtown."*

...and the AI Search feature returns the best-matching properties, each with
a **0–100 match score** and a short, specific **explanation** of why it fits.

If an `OPENAI_API_KEY` is configured, matching is powered by GPT. If it isn't,
the app **automatically falls back** to a deterministic rule-based matcher —
so the whole thing works end-to-end with zero configuration, no API key
required. See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for how that works.

## Features

- 🏘️ **Property browsing** — responsive card grid with images, price, location, beds/baths/area, filterable by listing type, property type, city, and bedroom count, sortable by price or recency.
- 🤖 **AI Property Search** — natural-language query → ranked recommendations with match scores and explanations (GPT-powered, with a transparent rule-based fallback).
- 📄 **Property details** — full image gallery, description, specs, amenity tags, and an interactive map (OpenStreetMap via Leaflet — no API key needed).
- ❤️ **Favorites** — save/remove properties, persisted server-side per anonymous browser session (no account needed).
- 🌗 **Dark mode**, smooth animations, and loading skeletons throughout.
- 📱 Fully responsive, from mobile to desktop.

## Screenshots

> Run the app locally (see below) and drop your own screenshots into
> `docs/screenshots/` using the filenames below — the embeds here are ready
> to go as soon as the images exist.

| | |
|---|---|
| ![Home page](docs/screenshots/home.png) | ![AI search results](docs/screenshots/ai-search.png) |
| Home page — browse & filter | AI Search — ranked matches with explanations |
| ![Property details](docs/screenshots/property-details.png) | ![Dark mode](docs/screenshots/dark-mode.png) |
| Property details with map | Dark mode |

## Tech Stack

**Frontend**
- [Next.js 15](https://nextjs.org/) (App Router, Server Components + Client islands)
- TypeScript
- Tailwind CSS v4
- [shadcn/ui](https://ui.shadcn.com/) (Base UI primitives)
- next-themes (dark mode), framer-motion (animations), react-leaflet (map)

**Backend**
- [FastAPI](https://fastapi.tiangolo.com/)
- SQLAlchemy 2.0 + Pydantic v2
- Uvicorn

**Database**
- SQLite (file-based, zero setup, auto-seeded on first run)

**AI**
- OpenAI GPT API (`gpt-4o-mini` by default), with an automatic rule-based fallback when no API key is configured

## Project Structure

```
homematch-ai/
├── frontend/          Next.js 15 app (App Router)
│   └── src/
│       ├── app/           routes: home, /properties/[id], /favorites
│       ├── components/    UI components + shadcn/ui primitives
│       └── lib/           API client, types, formatting helpers
├── backend/           FastAPI app
│   └── app/
│       ├── routers/       properties, favorites, ai_search
│       ├── services/      OpenAI integration + rule-based matcher
│       ├── models.py       SQLAlchemy models
│       ├── schemas.py       Pydantic request/response schemas
│       └── seed_data.py     demo listing dataset
└── docs/               API reference & architecture notes
```

## Installation

### Prerequisites
- Node.js 18.18+ and npm
- Python 3.11+
- (Optional) An [OpenAI API key](https://platform.openai.com/api-keys) for GPT-powered search

### 1. Clone and enter the project
```bash
git clone <your-fork-url> homematch-ai
cd homematch-ai
```

### 2. Backend setup
```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env       # optionally add your OPENAI_API_KEY here
python -m app.seed         # creates + seeds homematch.db with 28 demo listings
uvicorn app.main:app --reload --port 8000
```
The API is now running at `http://localhost:8000` (interactive docs at `/docs`).

### 3. Frontend setup
In a new terminal:
```bash
cd frontend
npm install
cp .env.local.example .env.local
npm run dev
```
Open **http://localhost:3000**.

That's it — the database is created and seeded automatically, and AI Search
works immediately via the rule-based fallback even without an OpenAI key.

### Environment variables

**`backend/.env`**
| Variable | Default | Description |
|---|---|---|
| `OPENAI_API_KEY` | *(none)* | Enables GPT-powered search. Falls back to rule-based matching if unset. |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model used for AI Search. |
| `FRONTEND_ORIGINS` | `http://localhost:3000,http://127.0.0.1:3000` | Comma-separated CORS allow-list. |
| `DATABASE_URL` | *(SQLite file in `backend/`)* | Override to point at a different database. |

**`frontend/.env.local`**
| Variable | Default | Description |
|---|---|---|
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000` | Base URL of the FastAPI backend. |

## API Reference

Full endpoint documentation: [`docs/API.md`](docs/API.md), or the
auto-generated interactive docs at `http://localhost:8000/docs` while the
backend is running.

## Future Improvements

- User accounts + real authentication (favorites are currently scoped to an anonymous per-browser id)
- Saved searches with notifications for new matching listings
- Image uploads for a real listing-management flow
- Pagination / infinite scroll for larger catalogs
- Conversational multi-turn AI search (follow-up refinements like *"cheaper, and closer to transit"*)
- Postgres support for production deployment

## License

MIT — see [LICENSE](LICENSE).
