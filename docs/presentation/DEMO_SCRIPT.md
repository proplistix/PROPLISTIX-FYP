# PROPLISTIX Phase 2 — Live Demo Script

**Group F26DS013 · UCP BSDS FYP · Phase 2 jury presentation — 16 January 2027**
(Document submission window: 5–7 January 2027. Project repository: https://github.com/proplistix/PROPLISTIX-FYP)
Target: **5 minutes** live demo (compressible to 3, expandable to 7).
Driver: **Usman** (mouse/keyboard). Narrator: **Zain**. Abdullah handles
questions and time. Swap freely — but only one person drives.

> Honesty rule for the whole demo: every listing, LDA status, amenity
> distance and tax rate on screen is **seeded sample/demo data**, labelled
> in the UI. Say this once at the start and once at the report; never let
> the jury think they are seeing live portal data or official LDA lists.

---

## Pre-demo checklist (do all of this before the jury enters)

- [ ] Start the server and leave it running:
  ```bash
  cd prototype/backend && ../.venv/bin/uvicorn app.main:app --port 8000
  ```
  (First-time setup only: create the venv, install
  `backend/requirements.txt`, and `npm install && npm run build` in
  `frontend/` — see `prototype/README.md`. Docker alternative:
  `docker compose up --build` from `prototype/`.)
- [ ] Open <http://localhost:8000> in the browser; confirm the listings
  page loads with 12 demo listings. Open <http://localhost:8000/docs> in a
  second tab (API contract) for the close.
- [ ] Register the demo account **before** the presentation if you want a
  clean login, or plan to register live (script below registers live —
  it shows validation). Demo credentials: `demo@proplistix.pk` /
  `Passw0rd!`. If the account already exists from rehearsal, either log
  in with it or register a fresh variant (`demo2@proplistix.pk`).
- [ ] Browser zoom **100–110%**, full-screen window, bookmarks bar hidden,
  notifications muted, other tabs closed. Test the projector resolution —
  text must be readable from the back row.
- [ ] Pre-open (but don't show yet) the two report screenshots as fallback
  tabs/images: `prototype/screenshots/03-verification-report-dha.png` and
  `04-verification-report-illegal.png`, plus the presentation PDF.
- [ ] Backup files on a USB stick **and** a second laptop/phone hotspot:
  `PROPLISTIX-Phase2-Presentation.pptx` + `.pdf`, the whole `prototype/`
  folder, `DEMO_SCRIPT.md`, `QA_PREP.md`, and the SDS PDF.
- [ ] Charger plugged in; laptop sleep disabled; mouse pointer size
  increased if the room is large.
- [ ] Rehearse once end-to-end on the actual demo laptop. Know the two
  listings by sight: **10 Marla Modern House in DHA Phase 6** (Approved,
  Trust ≈ 89) and **5 Marla Plot in Sajid Garden Housing Scheme,
  Ferozepur Road, PKR 35 Lakh** (Illegal, Trust ≈ 24).

## Minute-by-minute walkthrough

### 0:00–0:30 — Frame it honestly
**Say:** "This is our Phase 2 prototype: a working marketplace with three
of the eight verification agents running for real. The listings and LDA
statuses are seeded sample data, labelled DEMO on every card — official
data import is Sprint 1 work (22 Feb–14 Mar 2027). What is real is the software: the UI, the
API, the agents and the orchestrator."
**Click:** nothing yet; listings page already open.

### 0:30–1:30 — Marketplace (US-05, US-06)
**Click:** Area filter → **Johar Town**. Then sort → **Price: low to high**
(or the available price sort). Clear the filter back to **All areas**.
**Say:** "Twelve seeded Lahore listings. Prices in lakh and crore, sizes
in marla and kanal with square-foot equivalents, as our usability
requirements specify. Search and filters — area, type, bedrooms, price —
query the live FastAPI backend. Note the green button on every card:
verification lives at the point of browsing, which existing portals
don't offer."
**Click:** open the **10 Marla Modern House in DHA Phase 6** card
(details page, US-07). Point at specs, scheme/developer, source credit.
Don't generate the report yet — auth first.

### 1:30–2:00 — Auth (US-01, US-02) + favourites (US-04)
**Click:** **Sign up / Register**. Enter name and email, deliberately use
a weak password (e.g. `abc`) and submit.
**Say:** "Registration enforces the SRS password policy — 8 to 20
characters with upper, lower, digit and special character — with
field-level errors."
**Click:** fix the password to `Passw0rd!`, confirm, register, then log
in. Return to the DHA house and click the **heart** to save it; briefly
open **Saved** to show it persisted.
**Say:** "Passwords are bcrypt-hashed, sessions are JWTs, and saved
properties persist per user."

### 2:00–3:30 — Verification, good case (US-09, US-14, US-16, US-17)
**Click:** on the DHA Phase 6 house, **Generate Verification Report**
(buyer/seller filer status: leave both **Filer**).
**Say, walking top to bottom:**
- "The Master Orchestrator ran the agents concurrently. Three are live;
  five report **Unavailable** and the report still completes — that's
  requirement NFR-R1, partial results by design."
- "Partial Trust & Valuation Score: **89**, labelled partial because it's
  based on 3 of 8 agents — 45% of the total weight — and it names the
  contributing agents."
- "Property Verification: **Approved** badge, matched scheme entry with
  similarity, and the data source and list date stated — sample list,
  pending official import."
- "Neighbourhood: Livability Index **78/100** with per-amenity distances
  and bars — seeded distances today, OpenStreetMap Overpass in Sprint 2."
- "Taxation: itemised Section 236K purchase tax, stamp duty and
  registration, buyer total and total including price, seller's 236C
  shown separately, with the estimates-only disclaimer. Rates come from a
  configurable table, not hard-coded values."
- "Every score explains itself and names its source. Decision support,
  not legal or financial advice — the disclaimer is on the report."

### 3:30–5:00 — Verification, bad case (the money moment)
**Click:** back to **Listings**; open the **5 Marla Plot in Sajid Garden
Housing Scheme** (Ferozepur Road, PKR 35 Lakh — the suspiciously cheap
one). Set **Buyer filer status → Non-filer**. **Generate Verification
Report**.
**Say:**
- "Same one click, very different answer. Red **Illegal** badge with the
  critical warning: this scheme appears on the illegal list — sample list
  in the prototype, official LDA import in Sprint 1."
- "The Trust Score is **capped at 24**. That's deliberate design: an
  illegal scheme caps the score at 39 no matter how cheap or
  well-located the plot is. The average must never hide the biggest
  risk."
- "And as a non-filer, the tax bill is visibly higher — the buyer sees
  the true total cost before committing."
- "This is the exact loss PROPLISTIX exists to prevent: a cheap plot
  that looks like a bargain and isn't."

### 5:00–5:30 — Close (only if time)
**Click:** second tab, <http://localhost:8000/docs>.
**Say:** "The full API contract is documented here. Behind this demo:
50 automated tests passing at 90% backend coverage. Next sprints:
official LDA import, live Overpass amenities, the remaining five agents
including the XGBoost price model, and PostgreSQL/PostGIS. Happy to take
questions — or re-run any part live."

## If time is cut
- **3-minute version:** skip auth detail (log in with the pre-registered
  account), marketplace filter in 20 seconds, good report 60 seconds, bad
  report 60 seconds, close on the cap. Never cut the illegal case.
- **Slides-only version:** present slide 8 (Trust 89 vs 24) and narrate
  the same two reports from the screenshots.

## Fallback plan (if the live demo fails)
1. **Page won't load / server died:** don't debug in front of the jury.
   Say "Let me show you the captured run instead" and switch to the
   pre-opened screenshots (`01` marketplace → `03` Approved report →
   `04` Illegal report), narrating the identical script. The screenshots
   are from the real running prototype and are labelled as such in the
   SDS (Figures 11, 14, 14b).
2. **Projector/resolution problems:** present from the PDF export of the
   deck; zoom the browser to 125% for the report score.
3. **Account/login hiccup:** register a fresh email variant; if that
   fails, the marketplace and details still demo without login — only
   report generation needs auth, so fall back to screenshots for reports.
4. **Total laptop failure:** USB backup + second laptop; the PDF deck and
   screenshots carry the whole story without the server.

## What not to do
- Don't claim listings, LDA statuses, distances or tax rates are live or
  official. They are sample data — the labels are a feature, point at them.
- Don't promise the price model already achieves R² > 0.80; it is a
  Sprint 2 target, not a result.
- Don't improvise new features live ("we could also add…"). Note jury
  suggestions as backlog candidates instead — that's Agile, and it sounds
  professional.
