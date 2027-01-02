"""Parser tests for ingestion/lda_scraper.py using a synthetic table fixture
shaped like the LDA list pages (scheme / mauza / stage columns)."""

import importlib.util
import os

_PATH = os.path.join(os.path.dirname(__file__), "..", "..",
                     "ingestion", "lda_scraper.py")
_spec = importlib.util.spec_from_file_location("lda_scraper", _PATH)
lda = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lda)

FIXTURE = """
<html><body><table>
<tr><th>Sr</th><th>Scheme Name</th><th>Mauza / Location</th>
<th>Approval Stage</th><th>Developer</th></tr>
<tr><td>1</td><td>Etihad Town Housing Scheme</td><td>Rakh Khamba</td>
<td>Finally Approved</td><td>Etihad Town Pvt Ltd</td></tr>
<tr><td>2</td><td>Example Garden</td><td>Manawan</td>
<td>Technically Approved</td><td>Example Developers</td></tr>
</table></body></html>
"""


def test_parse_records_extracts_columns():
    records = lda.parse_records(FIXTURE, "Approved",
                                "https://lda.gop.pk/approved-schemes",
                                "2026-12-31T00:00:00+00:00")
    assert len(records) == 2
    assert records[0]["scheme_name"] == "Etihad Town Housing Scheme"
    assert records[0]["status"] == "Approved"
    assert records[0]["location"] == "Rakh Khamba"
    assert records[0]["approval_stage"] == "Finally Approved"
    assert records[0]["developer"] == "Etihad Town Pvt Ltd"
    assert records[0]["source_url"].endswith("/approved-schemes")


def test_challenge_page_detected():
    assert lda.is_challenge("<title>One moment, please...</title>")
    assert not lda.is_challenge(FIXTURE)


def test_no_table_no_records():
    assert lda.parse_records("<html><body>hi</body></html>", "Illegal",
                             "u", "t") == []


def test_records_from_browser_tables():
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "ingestion"))
    import lda_scraper
    tables = [[["SR#", "SCHEME", "LOCATION"],
               ["1", "Sajid Garden HS", "Mouza Tulspura, Canal Road, Lahore"],
               ["2", "GHANI BAGH", "—"]]]
    recs = lda_scraper._records_from_tables(
        tables, "Illegal", "https://lda.gop.pk/illegal-schemes", "2026-12-31")
    assert [r["scheme_name"] for r in recs] == ["Sajid Garden HS", "GHANI BAGH"]
    assert all(r["status"] == "Illegal" for r in recs)
