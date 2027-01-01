"""Property Verification Agent (EP-04 / US-09).

Fuzzy-matches a listing's housing-scheme name against the LDA approved /
under-process / illegal scheme lists and returns a legal-status badge:
Approved, Under Process, Illegal, Not Found, or Needs manual review for
uncertain matches (NFR-A2).

The scheme list is injected (repository pattern) so unit tests use a small
fixture and the official LDA lists can replace the seeded sample data
without changing this module.
"""

import re
from difflib import SequenceMatcher

from .base import agent_result

AGENT_NAME = "Property Verification"
MATCH_THRESHOLD = 0.85   # similarity >= 0.85 -> confident match
REVIEW_THRESHOLD = 0.65  # 0.65 <= similarity < 0.85 -> needs manual review

# Curated aliases: portal/demo scheme names -> exact LDA list record name.
# ONLY where a real LDA record clearly corresponds (verified against the
# 803-record official import, 31 Dec 2026). No alias = no invented legality:
# Johar Town / Model Town (authority/society schemes absent from the LDA
# private-scheme lists), Lake City (only Bella Verde/Bella Vista sub-scheme
# records exist) and Green Valley Heights (vs "GREEN VALLEY" illegal record,
# not clearly the same) deliberately have NO alias and stay manual-review.
SCHEME_ALIASES = {
    "valencia town": "Valencia Town Ph-I-Iv",        # Approved
    "wapda town": "Wapda Echs Ph-I",                  # Approved (WAPDA Employees Cooperative HS)
    "bahria orchard phase 2": "Bahria Orchard Phase-II, Housing Scheme",  # Illegal
    "bahria orchard phase ii": "Bahria Orchard Phase-II, Housing Scheme",  # Illegal
    # Added 2027-01-01 from real Graana listings vs official LDA records:
    "allama iqbal town nargis block": "ALLAMA IQBAL TOWN",   # Regular
    "allama iqbal town nizam block": "ALLAMA IQBAL TOWN",    # Regular
    "lda avenue phase 1": "LDA AVENUE-I",                    # Regular
    "sabzazar scheme": "SABZAZAR",                           # Regular
    "bahria town": "Bahria Town Sector A, B, C",             # Approved
}

_STATUS_SCORES = {
    "Approved": 95,
    "Regular": 95,
    "Under Process": 55,
    "Illegal": 5,
    "Not Found": 40,
    "Needs manual review": 45,
}


def _normalize(name: str) -> str:
    name = name.lower().strip()
    name = re.sub(r"[^a-z0-9 ]+", " ", name)
    name = re.sub(r"\s+", " ", name)
    # Expand/drop common portal abbreviations, e.g. "Sajid Gardn HS".
    name = re.sub(r"\b(hs|hsg|h/s)\b", "housing scheme", name)
    # Drop generic suffix words that portals add inconsistently.
    for suffix in (" housing scheme", " housing society", " scheme", " society"):
        if name.endswith(suffix):
            name = name[: -len(suffix)]
    return name.strip()


def _similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, _normalize(a), _normalize(b)).ratio()


def match_scheme_name(scheme_name, schemes):
    """Return (badge, best_match_dict_or_None, similarity).

    Raises ValueError for empty/None input (SRS unit test plan, US-09).
    """
    if scheme_name is None or not str(scheme_name).strip():
        raise ValueError("scheme_name is required")

    normalized = _normalize(str(scheme_name))
    # DHA phases are one authority/scheme family (seed alias record).
    if normalized.startswith(("dha phase", "dha town", "dha rahbar")):
        normalized = "dha lahore"
    alias_target = SCHEME_ALIASES.get(normalized)
    if alias_target:
        for scheme in schemes:
            if scheme["scheme_name"] == alias_target:
                return scheme["status"], scheme, 1.0

    best, best_score = None, 0.0
    for scheme in schemes:
        score = _similarity(str(scheme_name), scheme["scheme_name"])
        if score > best_score:
            best, best_score = scheme, score

    if best is None or best_score < REVIEW_THRESHOLD:
        return "Not Found", None, round(best_score, 3)
    if best_score < MATCH_THRESHOLD:
        return "Needs manual review", best, round(best_score, 3)
    return best["status"], best, round(best_score, 3)


def run(listing, schemes, data_source):
    badge, match, similarity = match_scheme_name(listing.get("scheme_name"), schemes)

    if badge == "Illegal":
        explanation = (
            "This scheme appears on the LDA list of illegal housing schemes "
            f"(matched entry: '{match['scheme_name']}', similarity {similarity:.0%}). "
            "Buying here carries a serious risk of the scheme being sealed or demolished."
        )
    elif badge in ("Approved", "Regular"):
        explanation = (
            f"The scheme matches '{match['scheme_name']}' on the LDA {badge.lower()} list "
            f"(similarity {similarity:.0%})."
        )
    elif badge == "Under Process":
        explanation = (
            f"The scheme matches '{match['scheme_name']}', whose LDA approval is "
            f"still under process (similarity {similarity:.0%}). Verify the current "
            "approval status before committing funds."
        )
    elif badge == "Needs manual review":
        explanation = (
            f"The closest LDA list entry is '{match['scheme_name']}' "
            f"(similarity {similarity:.0%}), which is below the confident-match "
            "threshold. This result needs manual review before it can be trusted."
        )
    else:
        explanation = (
            "No matching scheme was found in the LDA approved, under-process or "
            "illegal lists. This does not prove the scheme is legal — verify with "
            "the LDA One Window Cell before buying."
        )

    return agent_result(
        agent=AGENT_NAME,
        status="Done",
        score=_STATUS_SCORES[badge],
        explanation=explanation,
        data_source=data_source,
        details={
            "badge": badge,
            "matched_scheme": match["scheme_name"] if match else None,
            "matched_status": match["status"] if match else None,
            "similarity": similarity,
            "match_threshold": MATCH_THRESHOLD,
            "critical_warning": badge == "Illegal",
        },
    )
