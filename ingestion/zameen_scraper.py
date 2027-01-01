"""Zameen.com Lahore listings test scraper (portal #2, ingestion spike).

Search page (discovered 31 Dec 2026 from public search results):
  https://www.zameen.com/Houses_Property/Lahore-1-1.html
  (Lahore city id 1; pagination increments last number: Lahore-1-2.html;
  ~25 listings/page)
Detail pages:
  https://www.zameen.com/Property/<slug>-<listing_id>-<location_id>-1.html

Compliance:
- robots.txt (checked 31 Dec 2026): disallows /account, /ads/,
  /international/, area_min/area_max/load_all_prop parameters, and
  relative city links such as /Lahore* and /Bahria*. The search path
  /Houses_Property/Lahore-1-N.html and detail path /Property/... are
  NOT disallowed; this scraper only uses those, with no filter params.
- Real Chromium browser (Playwright) loads public pages like a normal
  visitor. No captcha solving / spoofing; Cloudflare automatic check is
  waited out, human captcha = operator clicks or stop.
- Polite: >=3 s between page loads (Zameen is stricter), cap 50.
- NO seller/agent personal data stored; phones/emails scrubbed.

Setup:  pip install -r ingestion/requirements.txt
        playwright install chromium
Run:    python3 ingestion/zameen_scraper.py            # headed, 50 cap
        python3 ingestion/zameen_scraper.py --limit 20 --headless

Output: ingestion/data/zameen_listings.json
"""

import argparse
import json
import os
import re
import time
from datetime import datetime, timezone
from html import unescape

BASE = "https://www.zameen.com"
SEARCH_URL = f"{BASE}/Houses_Property/Lahore-1-1.html"
OUT = os.path.join(os.path.dirname(__file__), "data", "zameen_listings.json")
DELAY_S = 3.0
SQFT_PER_MARLA = 272.25

PHONE_RE = re.compile(r"(\+?92|0)?[\s-]?3\d{2}[\s-]?\d{7}")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")


def scrub(text):
    if not text:
        return None
    text = EMAIL_RE.sub("[removed]", PHONE_RE.sub("[removed]", text))
    return re.sub(r"\s+", " ", text).strip()


def parse_price(text):
    """'PKR 3.15 Crore' / 'PKR 85 Lakh' / '54500000' -> int PKR or None."""
    if text is None:
        return None
    if isinstance(text, (int, float)):
        return int(text)
    m = re.search(r"([\d,]+(?:\.\d+)?)\s*(crore|cr|lakh|lac)?", str(text), re.I)
    if not m:
        return None
    value = float(m.group(1).replace(",", ""))
    unit = (m.group(2) or "").lower()
    if unit in ("crore", "cr"):
        value *= 10_000_000
    elif unit in ("lakh", "lac"):
        value *= 100_000
    return int(value)


def parse_size_marla(text):
    """'1 Kanal' -> 20, '9.7 Marla' -> 9.7, '2,250 sq ft' -> ~8.27."""
    if text is None:
        return None
    if isinstance(text, (int, float)):
        return float(text)
    m = re.search(r"([\d,]+(?:\.\d+)?)\s*(kanal|marla|sq\.?\s*ft|square feet|sq\.?\s*yd)",
                  str(text), re.I)
    if not m:
        return None
    value = float(m.group(1).replace(",", ""))
    unit = re.sub(r"[\s.]", "", m.group(2).lower())
    if unit == "kanal":
        return value * 20
    if unit == "marla":
        return value
    if unit in ("sqft", "squarefeet"):
        return round(value / SQFT_PER_MARLA, 2)
    if unit == "sqyd":
        return round(value * 9 / SQFT_PER_MARLA, 2)
    return None


def listing_id_from_url(url):
    m = re.search(r"-(\d+)-\d+-\d+\.html$", url or "")
    if m:
        return m.group(1)
    m = re.search(r"-(\d+)(?:\.html|/)?$", url or "")
    return m.group(1) if m else None


def parse_search_html(html):
    """Return de-duplicated absolute detail URLs from a search page."""
    urls, seen = [], set()
    for href in re.findall(r'href=["\']([^"\']*/Property/[^"\'?]+\.html)(?:\?[^"\']*)?["\']', html):
        url = href if href.startswith("http") else BASE + href
        url = url.split("?")[0]
        if url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


def _json_ld_objects(html):
    objects = []
    for block in re.findall(
            r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>',
            html, re.S | re.I):
        try:
            data = json.loads(unescape(block).strip())
        except (ValueError, TypeError):
            continue
        stack = data if isinstance(data, list) else [data]
        while stack:
            item = stack.pop()
            if isinstance(item, dict):
                objects.append(item)
                stack.extend(v for v in item.values()
                             if isinstance(v, (dict, list)))
            elif isinstance(item, list):
                stack.extend(item)
    return objects


def _first(obj, *keys):
    for key in keys:
        if isinstance(obj, dict) and obj.get(key) not in (None, ""):
            return obj[key]
    return None


def _strip_tags(html):
    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html,
                  flags=re.S | re.I)
    return scrub(unescape(re.sub(r"<[^>]+>", " ", text))) or ""


def _scheme_from_area(area):
    if not area:
        return None
    scheme = re.sub(r",?\s*Lahore\s*$", "", area).strip(" ,")
    scheme = re.sub(r"\s*-\s*Block\s+\w+$", "", scheme, flags=re.I)
    return scheme or None


def parse_listing_html(html, source_url, fetched_at):
    """Parse one Zameen detail page into the PROPLISTIX listing schema."""
    record = {
        "source": "Zameen",
        "source_url": source_url,
        "source_listing_id": listing_id_from_url(source_url),
        "title": None, "price_pkr": None, "size_marla": None,
        "property_type": None, "bedrooms": None, "bathrooms": None,
        "area": None, "scheme_name": None, "description": None,
        "fetched_at": fetched_at,
    }

    # 1) JSON-LD structured data (preferred).
    for obj in _json_ld_objects(html):
        offers = obj.get("offers") if isinstance(obj.get("offers"), dict) else {}
        record["title"] = record["title"] or _first(obj, "name", "headline")
        record["description"] = record["description"] or _first(obj, "description")
        record["price_pkr"] = record["price_pkr"] or parse_price(
            _first(offers, "price") or _first(obj, "price"))
        record["bedrooms"] = record["bedrooms"] or _first(
            obj, "numberOfBedrooms", "numberOfRooms")
        record["bathrooms"] = record["bathrooms"] or _first(
            obj, "numberOfBathroomsTotal", "numberOfBathrooms")
        size = _first(obj, "floorSize", "landSize", "size")
        if isinstance(size, dict):
            size = f"{size.get('value', '')} {size.get('unitText', '')}"
        record["size_marla"] = record["size_marla"] or parse_size_marla(size)
        address = obj.get("address")
        if isinstance(address, dict):
            record["area"] = record["area"] or _first(
                address, "addressLocality", "streetAddress")
        elif isinstance(address, str):
            record["area"] = record["area"] or address

    # 2) DOM / visible-text fallbacks.
    text = _strip_tags(html)
    if not record["title"]:
        m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
        record["title"] = scrub(unescape(re.sub(r"<[^>]+>", " ", m.group(1)))) if m else None
    if record["price_pkr"] is None:
        m = re.search(r"PKR\s*([\d,.]+\s*(?:Crore|Lakh|Lac)?)", text, re.I)
        record["price_pkr"] = parse_price(m.group(1)) if m else None
    if record["size_marla"] is None:
        m = re.search(r"Area\s*([\d,.]+\s*(?:Kanal|Marla))", text, re.I) or re.search(r"([\d,.]+\s*(?:Kanal|Marla))\s*(?:Land area)?", text, re.I)
        record["size_marla"] = parse_size_marla(m.group(1)) if m else None
    if record["bedrooms"] is None:
        m = re.search(r"Bedrooms\s*(\d+)\s*Beds?", text, re.I) or re.search(r"(\d+)\s*(?:Bedrooms|Beds)\b", text, re.I)
        record["bedrooms"] = int(m.group(1)) if m else None
    if record["bathrooms"] is None:
        m = re.search(r"Bathrooms\s*(\d+)\s*Baths?", text, re.I) or re.search(r"(\d+)\s*(?:Bathrooms|Baths)\b", text, re.I)
        record["bathrooms"] = int(m.group(1)) if m else None
    if not record["property_type"]:
        m = re.search(r"Property Type\s*(House|Flat|Apartment|Residential Plot|Plot|Building|Upper Portion|Lower Portion|Farm House)", text, re.I) or re.search(r"\b(House|Flat|Apartment|Residential Plot|Plot|"
                      r"Building|Upper Portion|Lower Portion|Farm House)\b"
                      r"\s*(?:Type|for Sale)", text, re.I)
        if not m and record["title"]:
            m = re.search(r"\b(House|Flat|Apartment|Plot|Building|"
                          r"Upper Portion|Lower Portion|Farm House)\b",
                          record["title"], re.I)
        record["property_type"] = m.group(1).title() if m else None
    if not record["area"] and record["title"]:
        m = re.search(r"for Sale in (.+?)(?:, Lahore)?(?:\s*-|\s*\||$)",
                      record["title"], re.I)
        record["area"] = m.group(1).strip() if m else None
    if not record["area"]:
        m = re.search(r"\b([A-Z][A-Za-z0-9 .&\'-]+?), Lahore ID\d+", text)
        record["area"] = m.group(1).strip() if m else None
    if not record["description"]:
        m = re.search(r"Description\s*(.+?)\s*(?:Agency Details|Property price|Built in year)", text, re.I) or re.search(r"About this property\s*(.+?)\s*(?:Property details|"
                      r"Similar Properties|Inquire about)", text, re.I)
        record["description"] = m.group(1) if m else None

    for key in ("bedrooms", "bathrooms"):
        if record[key] is not None:
            try:
                record[key] = int(float(record[key]))
            except (TypeError, ValueError):
                record[key] = None
    if record["area"]:
        record["area"] = re.sub(r",?\s*Lahore\s*$", "", scrub(record["area"])).strip(" ,")
    record["scheme_name"] = _scheme_from_area(record["area"])
    record["title"] = scrub(record["title"])
    desc = scrub(record["description"])
    record["description"] = desc[:500] if desc else None
    return record


def _launch(pw, headless):
    proxy_url = (os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
                 or os.environ.get("HTTP_PROXY") or os.environ.get("http_proxy"))
    kwargs = {"headless": headless}
    if proxy_url:
        from urllib.parse import unquote, urlsplit
        parts = urlsplit(proxy_url)
        proxy = {"server": f"{parts.scheme}://{parts.hostname}:{parts.port}"}
        if parts.username:
            proxy["username"] = unquote(parts.username)
        if parts.password:
            proxy["password"] = unquote(parts.password)
        kwargs["proxy"] = proxy
    # Persistent profile: Cloudflare clearance cookie survives between
    # runs, so daily runs rarely see the checkbox after the first solve.
    profile = os.path.join(os.path.dirname(__file__), ".browser-profile-zameen")
    return pw.chromium.launch_persistent_context(profile, **kwargs)


CHALLENGE_MARKERS = ("One moment, please", "Just a moment",
                     "Checking your browser", "cf-challenge",
                     "Verify you are human", "humbucker", "hb-challenge")


def _is_challenge(html):
    return any(m in html for m in CHALLENGE_MARKERS)


def _safe_content(page, tries=10):
    """page.content() throws while Cloudflare is auto-navigating after a
    check clears; wait and retry instead of failing the listing."""
    for _ in range(tries):
        try:
            return page.content()
        except Exception:
            page.wait_for_timeout(1000)
    return page.content()


def _goto(page, url, delay_s, challenge_wait_s=120):
    """Load a page, patiently waiting out Cloudflare's automatic JS check.

    The check normally clears by itself in a real browser (operator may
    need to click the checkbox). Navigating away before it finishes
    restarts it, and right after it clears the page auto-navigates, so
    content reads must tolerate in-flight navigation.
    """
    for attempt in range(3):
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            break
        except Exception as exc:
            if "interrupted by another navigation" in str(exc) and attempt < 2:
                # Previous page (post-Cloudflare redirect) still navigating.
                try:
                    page.wait_for_load_state("domcontentloaded", timeout=15000)
                except Exception:
                    pass
                page.wait_for_timeout(2000)
                continue
            raise
    waited = 0
    while _is_challenge(_safe_content(page)) and waited < challenge_wait_s:
        if waited == 0:
            print("  Cloudflare check detected — waiting for it to clear "
                  "(click the checkbox if shown; do not close browser)...",
                  flush=True)
        page.wait_for_timeout(3000)
        waited += 3
    try:
        page.wait_for_load_state("domcontentloaded", timeout=15000)
    except Exception:
        pass
    page.wait_for_timeout(int(delay_s * 1000))
    return _safe_content(page)


def _save(records, errors, urls, limit, search_url, fetched_at):
    payload = {"metadata": {
        "source": "Zameen.com Lahore houses for sale",
        "search_url": search_url,
        "extraction_method": "Playwright real-browser automation (public pages)",
        "fetched_at": fetched_at, "limit": limit,
        "urls_discovered": len(urls), "total_records": len(records),
        "errors": errors[:20],
        "note": "Test/sample scrape capped at limit; no seller/agent "
                "personal data stored."}, "records": records}
    if records:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, ensure_ascii=False)
    return payload


def scrape(headless=False, limit=50, delay_s=DELAY_S, search_url=SEARCH_URL):
    from playwright.sync_api import sync_playwright

    fetched_at = datetime.now(timezone.utc).isoformat()
    records, errors, urls = [], [], []
    with sync_playwright() as pw:
        browser = _launch(pw, headless)
        page = browser.pages[0] if browser.pages else browser.new_page()
        page_no = 1
        while len(urls) < limit:
            url = re.sub(r"Lahore-1-\d+\.html", f"Lahore-1-{page_no}.html", search_url)
            try:
                found = parse_search_html(_goto(page, url, delay_s))
            except Exception as exc:
                errors.append(f"search page {page_no}: {exc}")
                break
            if not found:
                # Save what the browser actually saw, for parser debugging.
                dbg = os.path.join(os.path.dirname(__file__), "data",
                                   "zameen_search_debug.html")
                os.makedirs(os.path.dirname(dbg), exist_ok=True)
                with open(dbg, "w", encoding="utf-8") as fh:
                    fh.write(_safe_content(page))
                print(f"No listing links found; saved page HTML to {dbg}",
                      flush=True)
            new = [u for u in found if u not in urls]
            if not new:
                break
            urls.extend(new)
            page_no += 1
        for i, url in enumerate(urls[:limit], 1):
            print(f"[{i}/{min(limit, len(urls))}] {url}", flush=True)
            try:
                rec = parse_listing_html(_goto(page, url, delay_s), url, fetched_at)
                if rec["price_pkr"] and not _is_challenge(rec["title"] or ""):
                    records.append(rec)
                    # Checkpoint after every listing: closing the browser
                    # or a crash never loses already-scraped records.
                    _save(records, errors, urls, limit, search_url, fetched_at)
                else:
                    errors.append(f"unparsed: {url}")
            except Exception as exc:
                errors.append(f"{url}: {exc}")
                if "has been closed" in str(exc):
                    print("Browser closed by operator; stopping. "
                          f"{len(records)} records already saved.", flush=True)
                    break
        browser.close()

    payload = _save(records, errors, urls, limit, search_url, fetched_at)
    if not records:
        print("No records extracted; existing data file left untouched.")
        print(json.dumps(payload["metadata"], indent=2))
        return payload
    print(json.dumps(payload["metadata"], indent=2))
    print(f"Wrote {OUT} ({len(records)} records)")
    return payload


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--headless", action="store_true")
    ap.add_argument("--delay", type=float, default=DELAY_S)
    ap.add_argument("--search-url", default=SEARCH_URL)
    args = ap.parse_args()
    scrape(headless=args.headless, limit=max(1, args.limit),
           delay_s=max(3.0, args.delay), search_url=args.search_url)
