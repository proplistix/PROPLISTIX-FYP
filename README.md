# PROPLISTIX — Phase 2 Prototype (Vertical Slice)


**Live demo:** https://proplistix.vercel.app (free Vercel hosting, seeded demo data)

**University of Central Punjab · BSDS Final Year Project · Group F26DS013**

A working vertical slice of PROPLISTIX, the Lahore property marketplace with
an autonomous multi-agent verification engine. Built for the Phase 2
(Agile Software Design Specification) submission and jury presentation:
a real listings marketplace UI plus **3 of the 8 worker agents running for
real**, coordinated by the Master Orchestrator into a partial
Trust & Valuation Score.

> **Honest scope:** listings, LDA scheme statuses, amenity distances and tax
> rates are **seeded sample/demo data** (labelled as such in the UI and API).
> They are not live portal listings, not the official LDA lists, and not
> current FBR rates. Official data import is planned for later sprints.

## What works

| Area | Stories | Notes |
|---|---|---|
| Register / login | US-01, US-02 | bcrypt hashing, JWT (60 min), SRS password rules, field errors, login lockout after 5 failed attempts |
| Browse listings | US-05 | 12 seeded Lahore listings, PKR lakh/crore, marla/kanal + sq ft |
| Search & filters | US-06 | Keyword, area, type, bedrooms, max price, sorting |
| Property details | US-07 | Specs, scheme/developer, OpenStreetMap link |
| Save favourites | US-04 | Heart toggle, saved-properties page |
| Property Verification agent | US-09 | Fuzzy scheme-name matching vs sample LDA lists; Approved / Under Process / Illegal / Not Found / Needs manual review badges |
| Neighbourhood agent | US-14 | Livability Index 0–100 from amenity distances (seeded; Overpass-ready seam) |
| Taxation agent | US-16 | Section 236K/236C + closing costs from a configurable rates table, filer/non-filer |
| Master Orchestrator | US-17 | Runs agents concurrently, 20 s timeout, partial results (NFR-R1), weighted partial Trust Score stating contributors; Illegal badge caps score at 39 |

The other five agents (Developer Reputation, Duplicate Detector, Flood
Risk, Shariah Validator, Price Predictor) return **Unavailable** in the
report, exactly as NFR-R1 allows, and are planned for Sprints 3–5.

## Run it

Prerequisites: Python 3.12+, Node 20+.

```bash
# 1. Backend dependencies (from prototype/)
python3 -m venv .venv
.venv/bin/pip install -r backend/requirements.txt

# 2. Build the frontend
cd frontend && npm install && npm run build && cd ..

# 3. Start the API (serves the built UI too)
cd backend && ../.venv/bin/uvicorn app.main:app --port 8000
```

Open <http://localhost:8000> — API docs at <http://localhost:8000/docs>.

For frontend development with hot reload: `cd frontend && npm run dev`
(Vite on :5173, proxies `/api` to :8000).

Docker (target deployment shape): `docker compose up --build`, then open
<http://localhost:8000>. PostgreSQL/PostGIS, Redis and Qdrant services for
the full architecture are behind the `target` profile:
`docker compose --profile target up`.

Demo account: register any account (e.g. `demo@proplistix.pk` /
`Passw0rd!`); the database seeds itself on first start.

## Tests

```bash
cd backend && ../.venv/bin/python -m pytest -q --cov=app
```

Unit tests mirror the SRS Phase 1 unit test plan (valid / invalid / edge
cases for `match_scheme_name()`, `calculate_withholding_tax()`,
`compute_livability_index()`, `aggregate_trust_score()` and
`validate_registration()`), plus API integration tests (auth flow, filters,
saved properties, verification reports for Approved and Illegal listings).

Latest run: **50 passed, 90% coverage** of the backend `app` package
(agents 88–100%).

## 5-minute jury demo script

1. **Listings (1 min):** Open the home page. Point out PKR crore/lakh
   pricing, marla/kanal sizes, DEMO LISTING labels. Filter to
   *Johar Town*, then sort by price. Open the DHA Phase 6 house.
2. **Auth (30 s):** Sign up with a weak password to show SRS validation,
   then register properly and log in. Save (♥) a property.
3. **Verification — good case (1.5 min):** On the DHA house, click
   *Generate Verification Report*. Walk through: Approved LDA badge with
   match similarity, Livability Index with per-amenity bars, itemised
   236K/stamp/registration costs and total. Note the partial Trust Score
   (≈89) and that it names the 3 contributing agents; the other 5 show
   Unavailable per NFR-R1.
4. **Verification — bad case (1.5 min):** Open the cheap Sajid Garden plot
   (Ferozepur Road), set buyer to *Non-filer*, generate the report: red
   **Illegal** badge with critical warning, score capped (Trust ≈24),
   higher non-filer tax. This is the core problem PROPLISTIX solves.
5. **Close (30 s):** Show `/docs` (API contract), mention 50 passing tests
   at 90% coverage, and the roadmap: official LDA import, Overpass
   amenities, remaining 5 agents, XGBoost price model, PostgreSQL/PostGIS.

## Architecture notes

- **Backend:** FastAPI, layered as `app/main.py` (API), `app/db.py`
  (persistence), `app/security.py` (bcrypt + JWT), `app/agents/*`
  (one independent module per agent, fixed JSON output contract
  `{agent, status, score, explanation, data_source, details}` — NFR-M2).
- **Orchestrator:** `asyncio.gather` + `asyncio.to_thread` with a 20 s
  per-agent timeout; weights renormalise over responding agents
  (Verification .30, Neighbourhood .15, Taxation .10 in this slice).
- **Frontend:** React + Vite + Tailwind, hash routing, served as static
  files by FastAPI in production mode. Listing covers are generated
  gradient/SVG placeholders — no copyrighted portal photos (NFR-L2).
- **Database:** SQLite for zero-setup prototyping; schema mirrors the SRS
  logical data model. Migration path: swap `app/db.py` connection for
  PostgreSQL/PostGIS (SQLAlchemy + Alembic planned Sprint 1), move
  `amenity_distances_m` to PostGIS geometry + Overpass cache, embeddings
  to Qdrant, scheduled ingestion to Celery/Redis.

## Honest limitations

- Seed/sample data everywhere (listings, LDA statuses, amenity distances,
  tax rates) — clearly labelled; not for real buying decisions.
- 3 of 8 agents implemented; Trust Score is explicitly *partial*.
- SQLite instead of PostgreSQL/PostGIS; no map view, compare, PDF export,
  admin panel or password-reset email yet (later sprints).
- Reports are decision support only — not legal, financial or religious
  advice (shown in the UI).
