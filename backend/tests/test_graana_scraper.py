import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "ingestion"))
import graana_scraper as g

URL = "https://www.graana.com/property/1-kanal-house-sale-dha-phase-6-lahore-1579041/"
FETCHED = "2026-12-31T00:00:00+00:00"

JSONLD_HTML = """
<html><head><script type="application/ld+json">
{"@type": "RealEstateListing",
 "name": "1 Kanal House for Sale in DHA Phase 6, Lahore",
 "description": "Corner house near park. Call 0300-1234567 or agent@example.com",
 "offers": {"@type": "Offer", "price": 85000000, "priceCurrency": "PKR"},
 "numberOfBedrooms": 5, "numberOfBathroomsTotal": 6,
 "floorSize": {"value": 1, "unitText": "Kanal"},
 "address": {"addressLocality": "DHA Phase 6, Lahore"}}
</script></head><body><h1>ignored</h1></body></html>
"""

DOM_HTML = """
<html><body>
<h1>10 Marla House for Sale in Valencia, Lahore</h1>
<div>Valencia, Lahore PKR 3.5 Crore 4 Bedrooms 5 Bathrooms
10 Marla Land area House Type</div>
<h2>About this property</h2><p>Near main boulevard. WhatsApp 0321 7654321</p>
<h2>Property details</h2><p>Type House Purpose For sale</p>
</body></html>
"""


def test_parse_price_units():
    assert g.parse_price("PKR 3.15 Crore") == 31_500_000
    assert g.parse_price("85 Lakh") == 8_500_000
    assert g.parse_price(54500000) == 54_500_000
    assert g.parse_price("n/a") is None


def test_parse_size_units():
    assert g.parse_size_marla("1 Kanal") == 20
    assert g.parse_size_marla("9.7 Marla") == 9.7
    assert g.parse_size_marla("2,722.5 sq ft") == 10.0


def test_parse_search_html_dedupes_and_absolutizes():
    html = ('<a href="/property/5-marla-house-sale-johar-town-lahore-111/">a</a>'
            '<a href="https://www.graana.com/property/5-marla-house-sale-johar-town-lahore-111/">dup</a>'
            '<a href="/sale/residential-properties-sale-Lahore-2/">search</a>'
            '<a href="/property/1-kanal-house-sale-dha-phase-6-lahore-222/?utm=x">b</a>')
    assert g.parse_search_html(html) == [
        "https://www.graana.com/property/5-marla-house-sale-johar-town-lahore-111/",
        "https://www.graana.com/property/1-kanal-house-sale-dha-phase-6-lahore-222/",
    ]


def test_parse_listing_jsonld_no_personal_data():
    rec = g.parse_listing_html(JSONLD_HTML, URL, FETCHED)
    assert rec["source"] == "Graana"
    assert rec["source_listing_id"] == "1579041"
    assert rec["price_pkr"] == 85_000_000
    assert rec["size_marla"] == 20
    assert rec["bedrooms"] == 5 and rec["bathrooms"] == 6
    assert rec["area"] == "DHA Phase 6"
    assert rec["scheme_name"] == "DHA Phase 6"
    assert "0300" not in rec["description"]
    assert "example.com" not in rec["description"]


def test_parse_listing_dom_fallback():
    rec = g.parse_listing_html(
        DOM_HTML,
        "https://www.graana.com/property/10-marla-house-sale-valencia-lahore-1576396/",
        FETCHED)
    assert rec["title"].startswith("10 Marla House")
    assert rec["price_pkr"] == 35_000_000
    assert rec["size_marla"] == 10
    assert rec["bedrooms"] == 4 and rec["bathrooms"] == 5
    assert rec["property_type"] == "House"
    assert rec["area"] == "Valencia"
    assert "0321" not in (rec["description"] or "")
