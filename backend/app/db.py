"""SQLite persistence for the Phase 2 prototype.

The production design (Phase 1 SRS) uses PostgreSQL + PostGIS. SQLite is
used here so the prototype runs anywhere with zero setup; the schema
mirrors the SRS logical data model and the migration path is documented
in the README.
"""

import json
import os
import sqlite3

from . import seed_data

DB_PATH = os.environ.get(
    "PROPLISTIX_DB",
    os.path.join(os.path.dirname(__file__), "..", "proplistix.db"),
)

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'Buyer',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS listings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    price_pkr INTEGER NOT NULL,
    size_marla REAL NOT NULL,
    property_type TEXT NOT NULL,
    bedrooms INTEGER NOT NULL DEFAULT 0,
    bathrooms INTEGER NOT NULL DEFAULT 0,
    area TEXT NOT NULL,
    scheme_name TEXT,
    developer TEXT,
    description TEXT,
    latitude REAL,
    longitude REAL,
    posted_on TEXT,
    source TEXT,
    cover_hue INTEGER DEFAULT 210,
    amenity_distances_m TEXT
);
CREATE TABLE IF NOT EXISTS lda_schemes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scheme_name TEXT NOT NULL,
    status TEXT NOT NULL,
    developer TEXT,
    list_date TEXT NOT NULL DEFAULT '2026-12-31'
);
CREATE TABLE IF NOT EXISTS tax_rates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tax_name TEXT NOT NULL,
    rate REAL NOT NULL,
    applies_to TEXT NOT NULL UNIQUE,
    finance_act_year TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS saved_properties (
    user_id INTEGER NOT NULL REFERENCES users(id),
    listing_id INTEGER NOT NULL REFERENCES listings(id),
    saved_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, listing_id)
);
CREATE TABLE IF NOT EXISTS verification_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id),
    listing_id INTEGER NOT NULL REFERENCES listings(id),
    trust_valuation_score INTEGER,
    report_json TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = connect()
    try:
        conn.executescript(SCHEMA)
        if conn.execute("SELECT COUNT(*) FROM listings").fetchone()[0] == 0:
            for item in seed_data.LISTINGS:
                conn.execute(
                    """INSERT INTO listings (title, price_pkr, size_marla,
                       property_type, bedrooms, bathrooms, area, scheme_name,
                       developer, description, latitude, longitude, posted_on,
                       source, cover_hue, amenity_distances_m)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (
                        item["title"], item["price_pkr"], item["size_marla"],
                        item["property_type"], item["bedrooms"], item["bathrooms"],
                        item["area"], item["scheme_name"], item["developer"],
                        item["description"], item["latitude"], item["longitude"],
                        item["posted_on"], item["source"], item["cover_hue"],
                        json.dumps(item["amenity_distances_m"]),
                    ),
                )
        if conn.execute("SELECT COUNT(*) FROM lda_schemes").fetchone()[0] == 0:
            for s in seed_data.load_lda_schemes()[0]:
                conn.execute(
                    "INSERT INTO lda_schemes (scheme_name, status, developer) VALUES (?,?,?)",
                    (s["scheme_name"], s["status"], s["developer"]),
                )
        if conn.execute("SELECT COUNT(*) FROM tax_rates").fetchone()[0] == 0:
            for r in seed_data.TAX_RATES:
                conn.execute(
                    """INSERT INTO tax_rates (tax_name, rate, applies_to, finance_act_year)
                       VALUES (?,?,?,?)""",
                    (r["tax_name"], r["rate"], r["applies_to"],
                     seed_data.TAX_FINANCE_ACT_YEAR),
                )
        conn.commit()
    finally:
        conn.close()


def listing_row_to_dict(row):
    d = dict(row)
    d["amenity_distances_m"] = json.loads(d["amenity_distances_m"] or "{}")
    d["size_sqft"] = round(d["size_marla"] * 272.25)
    d["size_kanal"] = round(d["size_marla"] / 20, 2)
    return d
