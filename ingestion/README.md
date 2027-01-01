# Ingestion spike — LDA official scheme lists (US-09 / US-24)

Test scraper for the Lahore Development Authority's public scheme lists.
Production ingestion is Sprint 1; this spike de-risks source access and
parsing, and the output shape is the one Sprint 1 will consume.

## Source
- https://lda.gop.pk/approved-schemes
- https://lda.gop.pk/illegal-schemes
- https://lda.gop.pk/regular-schemes

## Script method (`lda_scraper.py`, stdlib only)
- Checks `robots.txt` first. Finding on 31 Dec 2026: the file exists but is
  effectively empty (24 NUL bytes) — no restrictions published.
- Identifies as `PROPLISTIX-FYP research (UCP final-year project)`,
  ≥2 s between requests, 20 s timeout, ≤2 retries.
- Parses scheme tables (name, developer, location/mauza, approval stage),
  follows `?page=N` pagination links if present, writes normalized records
  with provenance (`source_url`, `fetched_at`) to `data/lda_schemes.json`.
- Script access result — 31 Dec 2026: all three lists returned HTTP 200 with
  a JS bot-check challenge page to the non-browser client. Per project policy
  the challenge was **not bypassed**.

## Extracted data — 31 Dec 2026 (live browser reading)
`data/lda_schemes.json` now contains **205 real records** transcribed from
the official lists as read in a live browser (the site's automatic
verification interstitial cleared on its own; nothing was bypassed).
Scheme names, mauza/location and approval stages keep the site's own
spellings, including its typos.

Coverage — partial, stated honestly:
- **Approved: 150 extracted.** The page shows no total and loads by
  infinite scroll; rows 1–150 (alphabetically, ending at Ghaus Farm Housing
  Scheme) were extracted. Rows beyond 150 are **not** in the file yet.
- **Illegal: 36 of 384 extracted** (pages 1–3 of 32). All 36 show
  Illegal Status = Active, Remarks = —. Row #1 is Sajid Garden HS,
  Mouza Tulspura, Canal Road, Lahore.
- **Regular: 19 of 19 — complete.**

Because coverage is partial, **absence from this file does not prove a
scheme is unapproved or legal**; the verification agent's Not Found /
Needs manual review badges must be read with that caveat until Sprint 1
completes the import (approved rows beyond 150, illegal pages 4–32).

## Backend wiring
`seed_data.load_lda_schemes` prefers `data/lda_schemes.json` when it
contains records and labels the data source with the partial coverage.
Only one demo alias is merged: **DHA Lahore** (DHA does not appear in the
extracted approved rows). Bahria Town and Sajid Garden match real official
records (Bahria Town Sector A, B, C / Sector-D — Finally Approved;
Sajid Garden HS — Illegal #1).

## Compliant refresh paths
Save each list page from a normal browser as `approved.html`,
`illegal.html`, `regular.html` in one folder, then:

```
python3 ingestion/lda_scraper.py --from-html <folder>
```

## Sprint 1 follow-ups
- Complete extraction: approved rows beyond 150, illegal pages 4–32.
- Ask LDA One Window for a data export / API access (cleanest path).
- Scheduled refresh with change detection; store in PostgreSQL.
- Portal scrapers come after LDA, one portal at a time (team decision).

## Browser mode (working automated scraper)

lda.gop.pk is behind Cloudflare's JS check, so plain HTTP gets a challenge
page. The scraper therefore also ships a real-browser mode (Playwright
Chromium) that loads the public lists like a normal visitor, scrolls the
approved list (infinite scroll) and paginates illegal/regular lists:

    pip install -r ingestion/requirements.txt
    playwright install chromium
    python3 ingestion/lda_scraper.py --mode browser          # headed
    python3 ingestion/lda_scraper.py --mode browser --headless

No captcha solving or fingerprint spoofing: if a captcha appears, stop and
use the official-export route (LDA One Window request, Sprint 1).

---

# Portal #1 — Graana.com Lahore listings (test scraper)

One portal at a time (team decision): Graana first, fully working and
tested before the next portal is designed.

## Source / URL pattern (discovered 31 Dec 2026)
- Search: `https://www.graana.com/sale/residential-properties-sale-Lahore-2/`
  (city id 2 = Lahore; area pages append `-<area_id>`, e.g. `-2-927` =
  Lahore Cantt; ~30 listings/page; pagination `?page=N`)
- Detail: `https://www.graana.com/property/<slug>-<listing_id>/`

## Compliance
- `robots.txt` allows property/search pages; disallows `/api/`, `/account`,
  `/dashboard`, sort/utm parameters — never touched.
- Plain HTTP gets 403, so Playwright Chromium loads public pages like a
  normal visitor. No captcha solving/spoofing.
- ≥2 s between page loads; default cap 50 listings (`--limit`).
- **No seller/agent personal data stored** (no names/phones/WhatsApp);
  phone/email patterns are scrubbed from descriptions too.

## Parser
JSON-LD structured data first (price PKR numeric, bedrooms, bathrooms,
size, locality), visible-text/DOM fallbacks second (PKR Crore/Lakh,
Marla/Kanal/sq ft, beds/baths, type, area from title). Output normalized
to the PROPLISTIX listing schema with provenance (`source`, `source_url`,
`source_listing_id`, `fetched_at`) in `data/graana_listings.json`.
Empty runs never overwrite an existing data file.

## Run (Zain / team machine)
```
git checkout feature/ingestion-spike
pip install -r ingestion/requirements.txt
playwright install chromium
python ingestion/graana_scraper.py            # headed, cap 50
python -c "import json; d=json.load(open('ingestion/data/graana_listings.json')); print(d['metadata'])"
git add ingestion/data/graana_listings.json
git commit -m "data: Graana Lahore sample listings via browser mode"
git push
```
Windows PowerShell: same commands (`python` instead of `python3`).

## VM run note
In the Muse sandbox VM the live run fails with
`ERR_TUNNEL_CONNECTION_FAILED` (sandbox egress proxy is incompatible with
Chromium — same as LDA; not a Graana block). Parser logic is unit-tested
with fixtures; the live run happens on a team machine.

---

# Portal #2 — Zameen.com Lahore listings (test scraper)

Built after Graana (one portal at a time). Code ready; live run pending
on a team machine (see VM note).

## Source / URL pattern (discovered 31 Dec 2026)
- Search: `https://www.zameen.com/Houses_Property/Lahore-1-1.html`
  (Lahore city id 1; pagination `Lahore-1-2.html`, `Lahore-1-3.html`…;
  ~25 listings/page)
- Detail: `https://www.zameen.com/Property/<slug>-<listing_id>-<location_id>-1.html`

## Compliance
- `robots.txt` checked 31 Dec 2026: disallows `/account`, `/ads/`,
  `/international/`, `area_min`/`area_max`/`load_all_prop` parameters and
  relative city links (`/Lahore*`, `/Bahria*`, …). The search path
  `/Houses_Property/Lahore-1-N.html` and detail path `/Property/…` are
  **not** disallowed; the scraper uses only those, no filter parameters.
- Playwright Chromium, headed default; Cloudflare automatic check is
  waited out (never navigated away from), no captcha solving/spoofing.
- ≥3 s between page loads (Zameen is stricter than Graana); cap 50.
- **No seller/agent personal data stored**; phones/emails scrubbed.
- Checkpoint save after every listing; empty runs never overwrite data.

## Parser
JSON-LD first, Zameen Details-table text fallback second
(Property Type / Bedrooms N Beds / Bathrooms N Baths / Area N Marla,
PKR Crore/Lakh). Same normalized schema as Graana, output
`data/zameen_listings.json`.

## Run (Zain / team machine)
```
git pull
python ingestion/zameen_scraper.py            # headed, cap 50
python -c "import json; d=json.load(open('ingestion/data/zameen_listings.json')); print(d['metadata'])"
git add ingestion/data/zameen_listings.json
git commit -m "data: Zameen Lahore sample listings via browser mode"
git push
```
If Cloudflare box appears: wait, don't close the browser (same as Graana).

## VM run note
Sandbox VM live run 31 Dec 2026: `ERR_TUNNEL_CONNECTION_FAILED` on search
page 1 (proxy vs Chromium, same as LDA/Graana — not a Zameen block).
0 records, no data file created. Parser unit-tested with fixtures.

---

# Loader — scraped data into the app DB (`load_listings.py`)

Links portal/LDA JSON to the frontend/API. Seeded demo behaviour is
unchanged unless this is run explicitly.

```
python ingestion/load_listings.py --dry-run          # report only
python ingestion/load_listings.py --lda              # upsert portals + refresh LDA
python ingestion/load_listings.py --db backend/proplistix.db
```
- Reads `data/graana_listings.json` / `data/zameen_listings.json` if present.
- Idempotent upsert by `(source, source_listing_id)`; provenance stored
  (`source`, `source_url`, `source_listing_id`, `fetched_at` columns added
  by migration if missing). Invalid records (no title/price/size/id) skipped.
- `--lda` replaces `lda_schemes` from `data/lda_schemes.json` in one go.
- Note: portal listings have no amenity distances yet (`{}`), so the
  Neighbourhood agent scores them low until Overpass (Sprint 2).

### Zameen finding (1 Jan 2027)
Zameen uses Humbucker bot verification escalating to hCaptcha image
challenges; verification failed even after manual solving in the
automation browser. Conclusion: Zameen actively blocks automated
access. Per project compliance rules we do not bypass captchas or
spoof fingerprints. Zameen scraper code is retained (parser tested)
but live ingestion is paused pending a data-partnership/API route.
Graana + LDA remain the working sources.
