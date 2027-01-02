"""Seed/demo data for the PROPLISTIX Phase 2 prototype.

IMPORTANT: All listings, LDA scheme statuses, amenity distances and tax
rates in this file are SAMPLE data created for demonstration. They are
NOT the official LDA lists, NOT live portal listings, and NOT current
FBR tax rates. Official data import is planned for later sprints
(US-20 / US-24) and tax rates are configurable by an administrator
(US-21) precisely because they change with each Finance Act.
"""

# Sample LDA scheme list (prototype only, pending official list import).
# status: Approved | Under Process | Illegal
LDA_SCHEMES = [
    {"scheme_name": "DHA Lahore", "status": "Approved", "developer": "Defence Housing Authority"},
    {"scheme_name": "Bahria Town Lahore", "status": "Approved", "developer": "Bahria Town (Pvt) Ltd"},
    {"scheme_name": "Johar Town", "status": "Approved", "developer": "Lahore Development Authority"},
    {"scheme_name": "Valencia Town", "status": "Approved", "developer": "Valencia Housing Society"},
    {"scheme_name": "Lake City", "status": "Approved", "developer": "Lake City Holdings"},
    {"scheme_name": "Wapda Town", "status": "Approved", "developer": "WAPDA Employees Cooperative Housing Society"},
    {"scheme_name": "Model Town", "status": "Approved", "developer": "Model Town Society"},
    {"scheme_name": "Bahria Orchard", "status": "Under Process", "developer": "Bahria Town (Pvt) Ltd"},
    {"scheme_name": "Al-Rehman Garden", "status": "Under Process", "developer": "Al-Rehman Developers"},
    {"scheme_name": "Sajid Garden Housing Scheme", "status": "Illegal", "developer": "Sajid Garden Developers"},
    {"scheme_name": "Al-Noor Garden Extension", "status": "Illegal", "developer": "Unknown"},
]

LDA_DATA_SOURCE = (
    "Seeded SAMPLE LDA scheme list (prototype demo data, list date 2026-12-31) "
    "— pending import of the official LDA approved / under-process / illegal lists"
)

# Configurable tax/closing-cost rates (sample values for the prototype;
# an administrator updates these when a new Finance Act is announced).
TAX_RATES = [
    {"tax_name": "Advance tax on purchase (Section 236K) — Filer", "rate": 0.03, "applies_to": "buyer_filer"},
    {"tax_name": "Advance tax on purchase (Section 236K) — Non-filer", "rate": 0.105, "applies_to": "buyer_non_filer"},
    {"tax_name": "Advance tax on sale (Section 236C) — Filer", "rate": 0.03, "applies_to": "seller_filer"},
    {"tax_name": "Advance tax on sale (Section 236C) — Non-filer", "rate": 0.10, "applies_to": "seller_non_filer"},
    {"tax_name": "Stamp duty (sample)", "rate": 0.01, "applies_to": "buyer_all_stamp"},
    {"tax_name": "Registration fee (sample)", "rate": 0.01, "applies_to": "buyer_all_registration"},
]
TAX_FINANCE_ACT_YEAR = "Sample rates (prototype) — verify against the current Finance Act"

# 12 demo listings. amenity_distances_m are seeded sample distances used by
# the Neighbourhood agent until the OpenStreetMap Overpass source replaces
# them (see agents/neighbourhood.py).
LISTINGS = [
    {
        "title": "10 Marla Modern House in DHA Phase 6",
        "price_pkr": 42500000, "size_marla": 10, "property_type": "House",
        "bedrooms": 5, "bathrooms": 6, "area": "DHA Phase 6",
        "scheme_name": "DHA Lahore", "developer": "Defence Housing Authority",
        "description": "Demo listing: double-height lobby, imported fittings, near sector park and commercial market.",
        "latitude": 31.4697, "longitude": 74.4072, "posted_on": "2026-12-20",
        "source": "Demo seed data", "cover_hue": 210,
        "amenity_distances_m": {"school": 650, "hospital": 1800, "mosque": 350, "market": 500, "transport": 900},
    },
    {
        "title": "10 Marla House in Bahria Town Sector C",
        "price_pkr": 31000000, "size_marla": 10, "property_type": "House",
        "bedrooms": 5, "bathrooms": 5, "area": "Bahria Town",
        "scheme_name": "Bahria Town Sector C", "developer": "Bahria Town (Pvt) Ltd",
        "description": "Demo listing: facing park, solid wood work, close to Grand Jamia Mosque and food street.",
        "latitude": 31.3674, "longitude": 74.1840, "posted_on": "2026-12-18",
        "source": "Demo seed data", "cover_hue": 150,
        "amenity_distances_m": {"school": 800, "hospital": 1200, "mosque": 600, "market": 700, "transport": 1500},
    },
    {
        "title": "5 Marla House in Johar Town Block H",
        "price_pkr": 18500000, "size_marla": 5, "property_type": "House",
        "bedrooms": 4, "bathrooms": 4, "area": "Johar Town",
        "scheme_name": "Johar Town", "developer": "Lahore Development Authority",
        "description": "Demo listing: triple-storey, near Emporium Mall and Expo Centre, ideal for a small family.",
        "latitude": 31.4691, "longitude": 74.2728, "posted_on": "2026-12-22",
        "source": "Demo seed data", "cover_hue": 35,
        "amenity_distances_m": {"school": 450, "hospital": 900, "mosque": 300, "market": 400, "transport": 350},
    },
    {
        "title": "10 Marla Residential Plot in Valencia Town",
        "price_pkr": 14500000, "size_marla": 10, "property_type": "Plot",
        "bedrooms": 0, "bathrooms": 0, "area": "Valencia Town",
        "scheme_name": "Valencia Town Housing Scheme", "developer": "Valencia Housing Society",
        "description": "Demo listing: possession-ready plot on a 40-ft road, utilities available, near main boulevard.",
        "latitude": 31.3910, "longitude": 74.2460, "posted_on": "2026-12-15",
        "source": "Demo seed data", "cover_hue": 95,
        "amenity_distances_m": {"school": 1100, "hospital": 2400, "mosque": 500, "market": 900, "transport": 1200},
    },
    {
        "title": "5 Marla House in Lake City Sector M7",
        "price_pkr": 16000000, "size_marla": 5, "property_type": "House",
        "bedrooms": 4, "bathrooms": 4, "area": "Lake City",
        "scheme_name": "Lake City", "developer": "Lake City Holdings",
        "description": "Demo listing: gated community, near golf course and Lake City Mall, 24/7 security.",
        "latitude": 31.3380, "longitude": 74.2430, "posted_on": "2026-12-21",
        "source": "Demo seed data", "cover_hue": 185,
        "amenity_distances_m": {"school": 950, "hospital": 2600, "mosque": 700, "market": 800, "transport": 2000},
    },
    {
        "title": "5 Marla Plot in DHA Phase 9 Town",
        "price_pkr": 9500000, "size_marla": 5, "property_type": "Plot",
        "bedrooms": 0, "bathrooms": 0, "area": "DHA Phase 9 Town",
        "scheme_name": "DHA Lahore", "developer": "Defence Housing Authority",
        "description": "Demo listing: investment plot near Bedian Road, development charges paid.",
        "latitude": 31.4020, "longitude": 74.4450, "posted_on": "2026-12-10",
        "source": "Demo seed data", "cover_hue": 260,
        "amenity_distances_m": {"school": 1600, "hospital": 3200, "mosque": 900, "market": 1400, "transport": 1100},
    },
    {
        "title": "8 Marla House in Bahria Orchard Phase 2",
        "price_pkr": 24000000, "size_marla": 8, "property_type": "House",
        "bedrooms": 5, "bathrooms": 5, "area": "Bahria Orchard",
        "scheme_name": "Bahria Orchard Phase 2", "developer": "Bahria Town (Pvt) Ltd",
        "description": "Demo listing: corner house, wide road, near Orchard Mall.",
        "latitude": 31.3300, "longitude": 74.2050, "posted_on": "2026-12-19",
        "source": "Demo seed data", "cover_hue": 20,
        "amenity_distances_m": {"school": 700, "hospital": 1900, "mosque": 450, "market": 650, "transport": 1700},
    },
    {
        "title": "5 Marla Plot in Sajid Garden Housing Scheme",
        "price_pkr": 3500000, "size_marla": 5, "property_type": "Plot",
        "bedrooms": 0, "bathrooms": 0, "area": "Ferozepur Road",
        "scheme_name": "Sajid Garden Housing Scheme", "developer": "Sajid Garden Developers",
        "description": "Demo listing: low-priced plot marketed on instalments. Included to demonstrate the Illegal badge.",
        "latitude": 31.3500, "longitude": 74.3200, "posted_on": "2026-12-23",
        "source": "Demo seed data", "cover_hue": 0,
        "amenity_distances_m": {"school": 2200, "hospital": 4500, "mosque": 1100, "market": 2000, "transport": 800},
    },
    {
        "title": "5 Marla House in Al-Rehman Garden Phase 2",
        "price_pkr": 12500000, "size_marla": 5, "property_type": "House",
        "bedrooms": 4, "bathrooms": 3, "area": "Al-Rehman Garden",
        "scheme_name": "Al-Rehman Garden", "developer": "Al-Rehman Developers",
        "description": "Demo listing: near Ring Road interchange, scheme status under process in sample data.",
        "latitude": 31.5850, "longitude": 74.3900, "posted_on": "2026-12-17",
        "source": "Demo seed data", "cover_hue": 55,
        "amenity_distances_m": {"school": 900, "hospital": 2800, "mosque": 400, "market": 1000, "transport": 600},
    },
    {
        "title": "10 Marla House in Wapda Town Phase 1",
        "price_pkr": 36000000, "size_marla": 10, "property_type": "House",
        "bedrooms": 5, "bathrooms": 6, "area": "Wapda Town",
        "scheme_name": "Wapda Town", "developer": "WAPDA Employees Cooperative Housing Society",
        "description": "Demo listing: mature neighbourhood, near Wapda Town market and schools.",
        "latitude": 31.4390, "longitude": 74.2660, "posted_on": "2026-12-16",
        "source": "Demo seed data", "cover_hue": 320,
        "amenity_distances_m": {"school": 500, "hospital": 1400, "mosque": 280, "market": 450, "transport": 700},
    },
    {
        "title": "1 Kanal House in Model Town Block C",
        "price_pkr": 95000000, "size_marla": 20, "property_type": "House",
        "bedrooms": 6, "bathrooms": 7, "area": "Model Town",
        "scheme_name": "Model Town", "developer": "Model Town Society",
        "description": "Demo listing: classic 1-kanal residence near Model Town Park, servant quarter, basement.",
        "latitude": 31.4820, "longitude": 74.3240, "posted_on": "2026-12-12",
        "source": "Demo seed data", "cover_hue": 280,
        "amenity_distances_m": {"school": 600, "hospital": 1100, "mosque": 400, "market": 550, "transport": 500},
    },
    {
        "title": "2 Bed Flat in Green Valley Heights, Johar Town",
        "price_pkr": 6500000, "size_marla": 3, "property_type": "Flat",
        "bedrooms": 2, "bathrooms": 2, "area": "Johar Town",
        "scheme_name": "Green Valley Heights", "developer": "Green Valley Builders",
        "description": "Demo listing: apartment block not present in the sample LDA list — demonstrates the Not Found badge.",
        "latitude": 31.4610, "longitude": 74.2850, "posted_on": "2026-12-24",
        "source": "Demo seed data", "cover_hue": 170,
        "amenity_distances_m": {"school": 550, "hospital": 1000, "mosque": 350, "market": 300, "transport": 250},
    },
]


# --- Official LDA import (ingestion spike) ---------------------------------
# ingestion/lda_scraper.py writes ingestion/data/lda_schemes.json. When that
# file contains records, they replace the sample list above. Demo-critical
# alias (DHA Lahore) is merged in because DHA does not appear in the
# extracted approved rows; Bahria Town and Sajid Garden match real official
# records (Bahria Town Sector A, B, C / Sajid Garden HS).
import json as _json
import os as _os

_OFFICIAL_PATH = _os.path.join(
    _os.path.dirname(__file__), "..", "..", "ingestion", "data", "lda_schemes.json")
_ALIASES = [s for s in LDA_SCHEMES if s["scheme_name"] == "DHA Lahore"]


def load_lda_schemes():
    """Return (schemes, data_source_label): official import if present."""
    try:
        with open(_OFFICIAL_PATH, encoding="utf-8") as fh:
            payload = _json.load(fh)
        records = payload.get("records", [])
    except (OSError, ValueError):
        records = []
    if not records:
        return LDA_SCHEMES, LDA_DATA_SOURCE
    schemes = [{"scheme_name": r["scheme_name"], "status": r["status"],
                "developer": r.get("developer") or "Unknown"} for r in records]
    names = {s["scheme_name"].lower() for s in schemes}
    schemes += [a for a in _ALIASES if a["scheme_name"].lower() not in names]
    fetched = payload.get("metadata", {}).get("fetched_at", "")[:10]
    counts = {}
    for r in records:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    breakdown = ", ".join(f"{counts[k]} {k.lower()}" for k in sorted(counts))
    label = (f"Official LDA scheme lists (lda.gop.pk, fetched {fetched}, "
             f"{len(records)} schemes: {breakdown}; DHA demo alias merged)")
    return schemes, label
