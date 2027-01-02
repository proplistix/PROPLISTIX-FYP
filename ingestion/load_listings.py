"""Load scraped portal listings + LDA schemes into the app SQLite DB.

Prepares linking scraped data to the frontend/API (Sprint 1 ingestion).
Seeded demo behaviour is unchanged by default: nothing runs unless this
script is invoked explicitly.

- Reads ingestion/data/graana_listings.json and zameen_listings.json
  (whichever exist), upserts into `listings` idempotently by
  (source, source_listing_id), storing provenance (source, source_url,
  fetched_at). Records missing title/price/size are skipped with a count.
- --lda refreshes `lda_schemes` from lda_schemes.json (replace-all inside
  a transaction).
- --dry-run reports what would change and writes nothing.

Usage:
    python3 ingestion/load_listings.py --dry-run
    python3 ingestion/load_listings.py [--lda] [--db path/to/proplistix.db]
"""

import argparse
import json
import os
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data")
DEFAULT_DB = os.environ.get(
    "PROPLISTIX_DB",
    os.path.join(HERE, "..", "backend", "proplistix.db"))
PORTAL_FILES = ("graana_listings.json", "zameen_listings.json")

PROVENANCE_COLUMNS = {
    "source_url": "TEXT",
    "source_listing_id": "TEXT",
    "fetched_at": "TEXT",
}


def ensure_provenance_columns(conn):
    cols = {r[1] for r in conn.execute("PRAGMA table_info(listings)")}
    for name, decl in PROVENANCE_COLUMNS.items():
        if name not in cols:
            conn.execute(f"ALTER TABLE listings ADD COLUMN {name} {decl}")
    conn.execute(
        "CREATE UNIQUE INDEX IF NOT EXISTS idx_listings_source_id "
        "ON listings(source, source_listing_id) "
        "WHERE source_listing_id IS NOT NULL")


def load_portal_records(data_dir=DATA_DIR):
    records = []
    for fname in PORTAL_FILES:
        path = os.path.join(data_dir, fname)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            payload = json.load(fh)
        records.extend(payload.get("records", []))
    return records


def _valid(rec):
    return bool(rec.get("title") and rec.get("price_pkr")
                and rec.get("size_marla") and rec.get("source_listing_id"))


def upsert_listings(conn, records, dry_run=False):
    stats = {"inserted": 0, "updated": 0, "skipped": 0}
    for rec in records:
        if not _valid(rec):
            stats["skipped"] += 1
            continue
        existing = conn.execute(
            "SELECT id FROM listings WHERE source=? AND source_listing_id=?",
            (rec.get("source"), str(rec["source_listing_id"]))).fetchone()
        values = (
            rec["title"], int(rec["price_pkr"]), float(rec["size_marla"]),
            rec.get("property_type") or "House",
            int(rec.get("bedrooms") or 0), int(rec.get("bathrooms") or 0),
            rec.get("area") or "Lahore", rec.get("scheme_name"),
            rec.get("description"), (rec.get("fetched_at") or "")[:10] or None,
            rec.get("source"), rec.get("source_url"),
            str(rec["source_listing_id"]), rec.get("fetched_at"),
            rec.get("latitude"), rec.get("longitude"),
        )
        if dry_run:
            stats["updated" if existing else "inserted"] += 1
            continue
        if existing:
            conn.execute(
                """UPDATE listings SET title=?, price_pkr=?, size_marla=?,
                   property_type=?, bedrooms=?, bathrooms=?, area=?,
                   scheme_name=?, description=?, posted_on=?, source=?,
                   source_url=?, source_listing_id=?, fetched_at=?,
                   latitude=?, longitude=?
                   WHERE id=?""", values + (existing[0],))
            stats["updated"] += 1
        else:
            conn.execute(
                """INSERT INTO listings (title, price_pkr, size_marla,
                   property_type, bedrooms, bathrooms, area, scheme_name,
                   description, posted_on, source, source_url,
                   source_listing_id, fetched_at, latitude, longitude,
                   cover_hue, amenity_distances_m)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,210,'{}')""", values)
            stats["inserted"] += 1
    return stats


def refresh_lda(conn, data_dir=DATA_DIR, dry_run=False):
    path = os.path.join(data_dir, "lda_schemes.json")
    if not os.path.exists(path):
        return {"lda_records": 0}
    with open(path, encoding="utf-8") as fh:
        records = json.load(fh).get("records", [])
    if dry_run or not records:
        return {"lda_records": len(records)}
    conn.execute("DELETE FROM lda_schemes")
    conn.executemany(
        "INSERT INTO lda_schemes (scheme_name, status, developer) VALUES (?,?,?)",
        [(r["scheme_name"], r["status"], r.get("developer") or "Unknown")
         for r in records])
    # DHA does not appear in LDA lists (separate authority); keep the
    # curated demo alias so DHA listings verify as Approved.
    conn.execute(
        "INSERT INTO lda_schemes (scheme_name, status, developer) "
        "VALUES ('DHA Lahore', 'Approved', 'Defence Housing Authority')")
    return {"lda_records": len(records)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--db", default=DEFAULT_DB)
    ap.add_argument("--data-dir", default=DATA_DIR)
    ap.add_argument("--lda", action="store_true",
                    help="also refresh lda_schemes from lda_schemes.json")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    records = load_portal_records(args.data_dir)
    conn = sqlite3.connect(args.db)
    try:
        # Schema must exist (run the app once, or init_db). Fail clearly.
        if not conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' "
                "AND name='listings'").fetchone():
            print("ERROR: listings table not found — start the app once "
                  "(init_db) or pass --db to an existing database.",
                  file=sys.stderr)
            return 1
        if not args.dry_run:
            ensure_provenance_columns(conn)
        else:
            cols = {r[1] for r in conn.execute("PRAGMA table_info(listings)")}
            if "source_listing_id" not in cols:
                # Dry-run against a pre-provenance DB: everything is new.
                stats = {"inserted": sum(1 for r in records if _valid(r)),
                         "updated": 0,
                         "skipped": sum(1 for r in records if not _valid(r))}
                result = {"dry_run": True, "portal_records": len(records), **stats}
                if args.lda:
                    result.update(refresh_lda(conn, args.data_dir, dry_run=True))
                print(json.dumps(result, indent=2))
                return 0
        stats = upsert_listings(conn, records, dry_run=args.dry_run)
        result = {"dry_run": args.dry_run, "portal_records": len(records), **stats}
        if args.lda:
            result.update(refresh_lda(conn, args.data_dir, dry_run=args.dry_run))
        if not args.dry_run:
            conn.commit()
        print(json.dumps(result, indent=2))
        return 0
    finally:
        conn.close()


if __name__ == "__main__":
    raise SystemExit(main())
