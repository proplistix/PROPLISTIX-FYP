import json
import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "ingestion"))
import load_listings as loader

REC = {
    "source": "Graana", "source_url": "https://www.graana.com/property/x-123/",
    "source_listing_id": "123", "title": "5 Marla House in Valencia",
    "price_pkr": 25000000, "size_marla": 5, "property_type": "House",
    "bedrooms": 4, "bathrooms": 5, "area": "Valencia",
    "scheme_name": "Valencia", "description": "Near park",
    "fetched_at": "2026-12-31T17:26:09+00:00",
}


def _db(tmp_path):
    path = str(tmp_path / "test.db")
    conn = sqlite3.connect(path)
    conn.executescript("""
        CREATE TABLE listings (id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL, price_pkr INTEGER NOT NULL,
            size_marla REAL NOT NULL, property_type TEXT NOT NULL,
            bedrooms INTEGER DEFAULT 0, bathrooms INTEGER DEFAULT 0,
            area TEXT NOT NULL, scheme_name TEXT, developer TEXT,
            description TEXT, latitude REAL, longitude REAL, posted_on TEXT,
            source TEXT, cover_hue INTEGER DEFAULT 210,
            amenity_distances_m TEXT);
        CREATE TABLE lda_schemes (id INTEGER PRIMARY KEY AUTOINCREMENT,
            scheme_name TEXT NOT NULL, status TEXT NOT NULL, developer TEXT,
            list_date TEXT DEFAULT '2026-12-31');
        INSERT INTO listings (title, price_pkr, size_marla, property_type, area, source)
            VALUES ('Demo', 100, 5, 'House', 'DHA', 'Demo seed data');
    """)
    conn.commit()
    return path, conn


def test_upsert_idempotent_and_provenance(tmp_path):
    _, conn = _db(tmp_path)
    loader.ensure_provenance_columns(conn)
    assert loader.upsert_listings(conn, [REC]) == {
        "inserted": 1, "updated": 0, "skipped": 0}
    changed = dict(REC, price_pkr=24000000)
    assert loader.upsert_listings(conn, [changed]) == {
        "inserted": 0, "updated": 1, "skipped": 0}
    rows = conn.execute(
        "SELECT price_pkr, source, source_url, source_listing_id "
        "FROM listings WHERE source='Graana'").fetchall()
    assert rows == [(24000000, "Graana", REC["source_url"], "123")]
    # Seeded demo row untouched.
    assert conn.execute(
        "SELECT COUNT(*) FROM listings WHERE source='Demo seed data'"
    ).fetchone()[0] == 1


def test_invalid_records_skipped(tmp_path):
    _, conn = _db(tmp_path)
    loader.ensure_provenance_columns(conn)
    bad = dict(REC, price_pkr=None)
    assert loader.upsert_listings(conn, [bad])["skipped"] == 1


def test_dry_run_writes_nothing(tmp_path):
    db_path, conn = _db(tmp_path)
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "graana_listings.json").write_text(
        json.dumps({"metadata": {}, "records": [REC]}))
    assert loader.main(["--db", db_path, "--data-dir", str(data_dir),
                        "--dry-run"]) == 0
    assert conn.execute("SELECT COUNT(*) FROM listings").fetchone()[0] == 1


def test_lda_refresh(tmp_path):
    _, conn = _db(tmp_path)
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "lda_schemes.json").write_text(json.dumps({"records": [
        {"scheme_name": "Sajid Garden HS", "status": "Illegal"},
        {"scheme_name": "Valencia Town Ph-I-Iv", "status": "Approved"},
    ]}))
    assert loader.refresh_lda(conn, str(data_dir)) == {"lda_records": 2}
    # 2 official records + curated DHA Lahore alias
    assert conn.execute("SELECT COUNT(*) FROM lda_schemes").fetchone()[0] == 3
