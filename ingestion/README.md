# Ingestion spike — LDA official scheme lists (US-09 / US-24)

Test scraper for the Lahore Development Authority's public scheme lists.
Production ingestion is Sprint 1; this spike de-risks source access and
parsing, and the output shape is the one Sprint 1 will consume.

## Source
- https://lda.gop.pk/approved-schemes
- https://lda.gop.pk/illegal-schemes
- https://lda.gop.pk/regular-schemes

## Method (`lda_scraper.py`, stdlib only)
- Checks `robots.txt` first. Finding on 31 Dec 2026: the file exists but is
  effectively empty (24 NUL bytes) — no restrictions published.
- Identifies as `PROPLISTIX-FYP research (UCP final-year project)`,
  ≥2 s between requests, 20 s timeout, ≤2 retries.
- Parses scheme tables (name, developer, location/mauza, approval stage),
  follows `?page=N` pagination links if present, writes normalized records
  with provenance (`source_url`, `fetched_at`) to `data/lda_schemes.json`.

## Run result — 31 Dec 2026: BLOCKED by bot-check
All three lists returned HTTP 200 with a JS challenge page
("One moment, please...", auto-reload script) to the non-browser client,
including with a browser user-agent. The tables are also JS-rendered.
Per project policy the challenge was **not bypassed**, so
`data/lda_schemes.json` currently records status `blocked` and 0 records,
and the prototype keeps using its labelled sample list.

## Compliant fallback (works today)
Save each list page from a normal browser as `approved.html`,
`illegal.html`, `regular.html` in one folder, then:

```
python3 ingestion/lda_scraper.py --from-html <folder>
```

The backend (`seed_data.load_lda_schemes`) automatically prefers
`ingestion/data/lda_schemes.json` when it contains records, updates the
data-source label to the official lists with fetch date, and merges
demo aliases (DHA Lahore, Bahria Town Lahore, Sajid Garden) if the
registered names differ.

## Sprint 1 follow-ups
- Ask LDA One Window for a data export / API access (cleanest path).
- Scheduled refresh with change detection; store in PostgreSQL.
- Portal scrapers come after LDA, one portal at a time (team decision).
