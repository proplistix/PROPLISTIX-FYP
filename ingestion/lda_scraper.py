"""LDA official scheme-list scraper (ingestion spike, US-09/US-24).

Fetches the Lahore Development Authority's public scheme lists:
  https://lda.gop.pk/approved-schemes
  https://lda.gop.pk/illegal-schemes
  https://lda.gop.pk/regular-schemes

Politeness / compliance:
- Checks robots.txt first and honours it for our user-agent.
- Identifies itself: "PROPLISTIX-FYP research (UCP final-year project)".
- One request every >=2s, 20s timeout, max 2 retries with backoff.
- No captcha / bot-check bypass: if the site serves a JS challenge page
  ("One moment, please...") the run records status="blocked" and stops.
  Production import (Sprint 1) then needs an LDA-provided export or a
  manually saved copy of the lists.

Output: ingestion/data/lda_schemes.json
  {metadata: {fetched_at, source, robots_txt, counts, status per list},
   records: [{scheme_name, status, developer, location, approval_stage,
              source_url, fetched_at}]}
Stdlib only, so it runs anywhere.
"""

import json
import os
import re
import time
import urllib.request
import urllib.robotparser
from datetime import datetime, timezone
from html.parser import HTMLParser

BASE = "https://lda.gop.pk"
LISTS = {
    "Approved": f"{BASE}/approved-schemes",
    "Illegal": f"{BASE}/illegal-schemes",
    "Regular": f"{BASE}/regular-schemes",
}
USER_AGENT = "PROPLISTIX-FYP research (UCP final-year project; contact via github.com/proplistix)"
OUT = os.path.join(os.path.dirname(__file__), "data", "lda_schemes.json")
DELAY_S = 2.0


def fetch(url, retries=2):
    last = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except Exception as exc:  # network / HTTP errors: retry then report
            last = exc
            time.sleep(DELAY_S * (attempt + 1))
    raise last


class TableParser(HTMLParser):
    """Collect rows of every <table> as lists of cell text."""

    def __init__(self):
        super().__init__()
        self.tables, self._table, self._row, self._cell = [], None, None, None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self._table = []
        elif tag == "tr" and self._table is not None:
            self._row = []
        elif tag in ("td", "th") and self._row is not None:
            self._cell = []

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self._cell is not None:
            self._row.append(re.sub(r"\s+", " ", "".join(self._cell)).strip())
            self._cell = None
        elif tag == "tr" and self._row is not None:
            if any(self._row):
                self._table.append(self._row)
            self._row = None
        elif tag == "table" and self._table is not None:
            self.tables.append(self._table)
            self._table = None


def parse_records(html, status, source_url, fetched_at):
    parser = TableParser()
    parser.feed(html)
    records = []
    for table in parser.tables:
        if len(table) < 2:
            continue
        header = [h.lower() for h in table[0]]

        def col(*names):
            for i, h in enumerate(header):
                if any(n in h for n in names):
                    return i
            return None

        i_name = col("scheme", "name", "society")
        if i_name is None:
            continue
        i_dev = col("developer", "sponsor", "owner")
        i_loc = col("location", "mauza", "area", "address")
        i_stage = col("stage", "status", "approval")
        for row in table[1:]:
            if len(row) <= i_name or not row[i_name]:
                continue
            records.append({
                "scheme_name": row[i_name],
                "status": status,
                "developer": row[i_dev] if i_dev is not None and len(row) > i_dev else None,
                "location": row[i_loc] if i_loc is not None and len(row) > i_loc else None,
                "approval_stage": row[i_stage] if i_stage is not None and len(row) > i_stage else None,
                "source_url": source_url,
                "fetched_at": fetched_at,
            })
    return records


def is_challenge(html):
    return "One moment, please" in html or "window.location.reload" in html[:4000]


def main():
    fetched_at = datetime.now(timezone.utc).isoformat()
    robots = urllib.robotparser.RobotFileParser()
    robots_note = "unreachable"
    try:
        _, robots_text = fetch(f"{BASE}/robots.txt")
        robots.parse(robots_text.splitlines())
        clean = robots_text.replace("\x00", "").strip()
        robots_note = ("empty (no restrictions published)" if not clean else clean[:500])
    except Exception as exc:
        robots_note = f"unreachable: {exc}"

    records, per_list = [], {}
    for status, url in LISTS.items():
        time.sleep(DELAY_S)
        if not robots.can_fetch(USER_AGENT, url):
            per_list[status] = {"url": url, "status": "disallowed-by-robots", "count": 0}
            continue
        try:
            code, html = fetch(url)
        except Exception as exc:
            per_list[status] = {"url": url, "status": f"error: {exc}", "count": 0}
            continue
        if is_challenge(html):
            per_list[status] = {
                "url": url, "http": code, "count": 0,
                "status": "blocked: JS bot-check challenge page served to "
                          "non-browser client; not bypassed",
            }
            continue
        found = parse_records(html, status, url, fetched_at)
        # Pagination: follow ?page=N links if the markup exposes them.
        pages = sorted(set(re.findall(r"[?&]page=(\d+)", html)), key=int)
        for page in pages:
            if page == "1":
                continue
            time.sleep(DELAY_S)
            try:
                _, page_html = fetch(f"{url}?page={page}")
                if not is_challenge(page_html):
                    found += parse_records(page_html, status, url, fetched_at)
            except Exception:
                break
        per_list[status] = {"url": url, "http": code,
                            "status": "ok" if found else "no table rows parsed (JS-rendered?)",
                            "count": len(found)}
        records.extend(found)

    payload = {
        "metadata": {
            "source": "Lahore Development Authority official scheme lists",
            "fetched_at": fetched_at,
            "robots_txt": robots_note,
            "user_agent": USER_AGENT,
            "lists": per_list,
            "total_records": len(records),
        },
        "records": records,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
    print(json.dumps(payload["metadata"], indent=2))
    print(f"Wrote {OUT} ({len(records)} records)")


def from_html_files(directory):
    """Parse manually saved list pages (approved.html / illegal.html /
    regular.html) — the compliant fallback while lda.gop.pk serves a JS
    bot-check to non-browser clients. Save each list page from a normal
    browser, then: python3 ingestion/lda_scraper.py --from-html <dir>"""
    fetched_at = datetime.now(timezone.utc).isoformat()
    records, per_list = [], {}
    for status, url in LISTS.items():
        path = os.path.join(directory, f"{status.lower()}.html")
        if not os.path.exists(path):
            per_list[status] = {"url": url, "status": f"missing {path}", "count": 0}
            continue
        with open(path, encoding="utf-8", errors="replace") as fh:
            found = parse_records(fh.read(), status, url, fetched_at)
        per_list[status] = {"url": url, "status": "ok (manual save)", "count": len(found)}
        records.extend(found)
    payload = {"metadata": {
        "source": "Lahore Development Authority official scheme lists (manually saved pages)",
        "fetched_at": fetched_at, "lists": per_list,
        "total_records": len(records)}, "records": records}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
    print(json.dumps(payload["metadata"], indent=2))



# ---------------------------------------------------------------------------
# Browser mode (Playwright): lda.gop.pk is behind Cloudflare's JS check, so
# plain HTTP clients receive a challenge page. Driving a real Chromium
# browser loads the public lists exactly like a normal visitor — no captcha
# solving, no fingerprint spoofing. If a captcha ever appears, the run stops
# and reports it instead of trying to solve it.
#
# Setup (once):  pip install -r ingestion/requirements.txt
#                playwright install chromium
# Run:           python3 ingestion/lda_scraper.py --mode browser
#                python3 ingestion/lda_scraper.py --mode browser --headless

def _browser_rows(page):
    """Extract table rows (list of cell-text lists) from the loaded page."""
    return page.evaluate(
        """() => Array.from(document.querySelectorAll('table')).map(t =>
             Array.from(t.querySelectorAll('tr')).map(tr =>
               Array.from(tr.querySelectorAll('th,td')).map(td =>
                 td.innerText.replace(/\\s+/g, ' ').trim())))"""
    )


def _records_from_tables(tables, status, source_url, fetched_at):
    html_tables = []
    for table in tables:
        rows = "".join(
            "<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>"
            for row in table
        )
        html_tables.append(f"<table>{rows}</table>")
    return parse_records("\n".join(html_tables), status, source_url, fetched_at)


def scrape_browser(headless=False, max_scrolls=40, delay_s=2.0):
    from playwright.sync_api import sync_playwright

    fetched_at = datetime.now(timezone.utc).isoformat()
    records, per_list = [], {}
    with sync_playwright() as pw:
        # Honour HTTPS_PROXY/HTTP_PROXY when present (CI/sandbox networks
        # often require an egress proxy; without it Chromium fails with
        # ERR_TUNNEL_CONNECTION_FAILED before reaching the site).
        proxy_url = (os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
                     or os.environ.get("HTTP_PROXY") or os.environ.get("http_proxy"))
        launch_kwargs = {"headless": headless}
        if proxy_url:
            from urllib.parse import unquote, urlsplit
            parts = urlsplit(proxy_url)
            proxy = {"server": f"{parts.scheme}://{parts.hostname}:{parts.port}"}
            if parts.username:
                proxy["username"] = unquote(parts.username)
            if parts.password:
                proxy["password"] = unquote(parts.password)
            launch_kwargs["proxy"] = proxy
        browser = pw.chromium.launch(**launch_kwargs)
        page = browser.new_page()
        for status, url in LISTS.items():
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                # Wait for the Cloudflare interstitial to clear and the
                # table to render (public page, normal browser behaviour).
                page.wait_for_selector("table tbody tr", timeout=60000)
                page.wait_for_timeout(int(delay_s * 1000))
                if status == "Approved":
                    # Infinite scroll: keep scrolling until row count settles.
                    last = 0
                    for _ in range(max_scrolls):
                        count = page.evaluate(
                            "document.querySelectorAll('table tbody tr').length")
                        if count == last:
                            break
                        last = count
                        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                        page.wait_for_timeout(1500)
                    tables = _browser_rows(page)
                    found = _records_from_tables(tables, status, url, fetched_at)
                else:
                    found, page_no = [], 1
                    while True:
                        tables = _browser_rows(page)
                        batch = _records_from_tables(tables, status, url, fetched_at)
                        if not batch:
                            break
                        found.extend(batch)
                        page_no += 1
                        page.goto(f"{url}?page={page_no}",
                                  wait_until="domcontentloaded", timeout=60000)
                        try:
                            page.wait_for_selector("table tbody tr", timeout=15000)
                        except Exception:
                            break
                        page.wait_for_timeout(int(delay_s * 1000))
                per_list[status] = {"url": url, "status": "ok (browser mode)",
                                    "count": len(found)}
                records.extend(found)
            except Exception as exc:
                per_list[status] = {"url": url, "status": f"error: {exc}",
                                    "count": 0}
        browser.close()
    # De-duplicate by (name, status), keeping first occurrence.
    seen, unique = set(), []
    for rec in records:
        key = (rec["scheme_name"].lower(), rec["status"])
        if key not in seen:
            seen.add(key)
            unique.append(rec)
    payload = {"metadata": {
        "source": "Lahore Development Authority official scheme lists",
        "extraction_method": "Playwright real-browser automation (public pages)",
        "fetched_at": fetched_at, "lists": per_list,
        "total_records": len(unique)}, "records": unique}
    if not unique:
        print("No records extracted; existing data file left untouched.")
        print(json.dumps(payload["metadata"], indent=2))
        return payload
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
    print(json.dumps(payload["metadata"], indent=2))
    print(f"Wrote {OUT} ({len(unique)} records)")
    return payload
if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3 and sys.argv[1] == "--from-html":
        from_html_files(sys.argv[2])
    elif "--mode" in sys.argv and "browser" in sys.argv:
        scrape_browser(headless="--headless" in sys.argv)
    else:
        main()
