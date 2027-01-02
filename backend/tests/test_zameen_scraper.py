import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "ingestion"))
import zameen_scraper as z

URL = ("https://www.zameen.com/Property/"
       "lake_city_sector_m_7_5_marla_house_for_sale-55138528-15743-1.html")
FETCHED = "2026-12-31T00:00:00+00:00"

JSONLD_HTML = """
<html><head><script type="application/ld+json">
{"@type": "RealEstateListing",
 "name": "5 Marla House For Sale in Lake City",
 "description": "Corner house. Call 0300-1234567",
 "offers": {"@type": "Offer", "price": 37400000, "priceCurrency": "PKR"},
 "numberOfBedrooms": 4, "numberOfBathroomsTotal": 5,
 "floorSize": {"value": 5, "unitText": "Marla"},
 "address": {"addressLocality": "Lake City, Lahore"}}
</script></head><body><h1>ignored</h1></body></html>
"""

# Mirrors Zameen detail-page visible text structure (Details table).
DOM_HTML = """
<html><body>
<h1>5 Marla Corner House For Sale in Lake City M7 C1 Lake City, Lahore ID55138528 - Zameen.com</h1>
<div>Details Property Type House Purpose For Sale Bedrooms 4 Beds
Bathrooms 5 Baths Area 5 Marla Posted On 24 December 2026
Property ID 55138528</div>
<h2>Description</h2><p>Beautifully designed corner house near park.
WhatsApp 0321 7654321</p>
<div>Agency Details Some Agency Agent: Someone</div>
<div>Property price PKR 3.74 Crore</div>
</body></html>
"""

SEARCH_HTML = """
<html><body>
<a href="/Property/dha_house-55111111-100-1.html">a</a>
<a href="https://www.zameen.com/Property/bahria_house-55222222-200-1.html?x=1">b</a>
<a href="/Property/dha_house-55111111-100-1.html">dup</a>
<a href="/Lahore-1.html">disallowed relative city link, must be ignored</a>
<a href="/account/login">ignored</a>
</body></html>
"""


def test_listing_id():
    assert z.listing_id_from_url(URL) == "55138528"


def test_search_links_dedupe_and_robots_paths():
    urls = z.parse_search_html(SEARCH_HTML)
    assert len(urls) == 2
    assert all("/Property/" in u for u in urls)


def test_jsonld_parse_and_scrub():
    r = z.parse_listing_html(JSONLD_HTML, URL, FETCHED)
    assert r["source"] == "Zameen"
    assert r["source_listing_id"] == "55138528"
    assert r["price_pkr"] == 37400000
    assert r["size_marla"] == 5
    assert r["bedrooms"] == 4 and r["bathrooms"] == 5
    assert r["area"] == "Lake City"
    assert "0300" not in (r["description"] or "")


def test_dom_fallback_parse():
    r = z.parse_listing_html(DOM_HTML, URL, FETCHED)
    assert r["price_pkr"] == 37400000
    assert r["size_marla"] == 5
    assert r["bedrooms"] == 4 and r["bathrooms"] == 5
    assert r["property_type"] == "House"
    assert "0321" not in (r["description"] or "")
    assert "Someone" not in (r["description"] or "")
