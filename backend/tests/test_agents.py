"""Unit tests mirroring the SRS Phase 1 unit test plan (Section 5.2)."""

import pytest

from app import seed_data
from app.agents import neighbourhood, orchestrator, property_verification, taxation
from app.agents.property_verification import match_scheme_name
from app.agents.base import agent_result, unavailable

SCHEMES = seed_data.LDA_SCHEMES
RATES = seed_data.TAX_RATES


# ------------------------------------------------ Property Verification (US-09)
def test_match_illegal_exact():
    badge, match, sim = property_verification.match_scheme_name(
        "Sajid Garden Housing Scheme", SCHEMES)
    assert badge == "Illegal" and sim >= 0.85
    assert match["scheme_name"] == "Sajid Garden Housing Scheme"


def test_match_misspelling_and_case_and_spaces():
    badge, _, sim = property_verification.match_scheme_name("  sajid gardn hs ", SCHEMES)
    assert badge == "Illegal" and sim >= 0.85


def test_match_approved_with_suffix():
    badge, match, _ = property_verification.match_scheme_name(
        "Valencia Town Housing Scheme", SCHEMES)
    assert badge == "Approved" and match["scheme_name"] == "Valencia Town"


def test_match_under_process():
    badge, _, _ = property_verification.match_scheme_name("Bahria Orchard", SCHEMES)
    assert badge == "Under Process"


def test_match_not_found():
    badge, match, sim = property_verification.match_scheme_name(
        "Green Valley Heights", SCHEMES)
    assert badge == "Not Found" and match is None and sim < 0.65


def test_match_uncertain_needs_manual_review():
    badge, match, sim = property_verification.match_scheme_name(
        "Bahria Town Extension", SCHEMES)
    assert badge == "Needs manual review" and match is not None
    assert 0.65 <= sim < 0.85


@pytest.mark.parametrize("bad", ["", "   ", None])
def test_match_empty_raises(bad):
    with pytest.raises(ValueError):
        property_verification.match_scheme_name(bad, SCHEMES)


def test_verification_agent_output_contract():
    listing = {"scheme_name": "Sajid Garden Housing Scheme"}
    result = property_verification.run(listing, SCHEMES, "test source")
    assert set(result) == {"agent", "status", "score", "explanation",
                           "data_source", "details"}
    assert result["status"] == "Done" and result["details"]["badge"] == "Illegal"
    assert result["details"]["critical_warning"] is True
    assert "illegal housing schemes" in result["explanation"]


# ------------------------------------------------------- Taxation (US-16)
def test_withholding_tax_filer_and_non_filer():
    filer = taxation.calculate_withholding_tax(10_000_000, "236K", "filer", RATES)
    non_filer = taxation.calculate_withholding_tax(10_000_000, "236K", "non_filer", RATES)
    assert filer["amount_pkr"] == round(10_000_000 * filer["rate"])
    assert non_filer["amount_pkr"] > filer["amount_pkr"]


def test_withholding_tax_seller_section():
    result = taxation.calculate_withholding_tax(10_000_000, "236C", "filer", RATES)
    assert "236C" in result["tax_name"]


def test_tax_zero_and_very_large_value():
    assert taxation.calculate_withholding_tax(0, "236K", "filer", RATES)["amount_pkr"] == 0
    big = taxation.calculate_withholding_tax(10_000_000_000, "236K", "filer", RATES)
    assert big["amount_pkr"] == round(10_000_000_000 * big["rate"])


@pytest.mark.parametrize("value,section,status", [
    (-1, "236K", "filer"),
    (1000, "999Z", "filer"),
    (1000, "236K", "unknown"),
])
def test_tax_invalid_inputs_raise(value, section, status):
    with pytest.raises(ValueError):
        taxation.calculate_withholding_tax(value, section, status, RATES)


def test_closing_costs_total():
    costs = taxation.calculate_closing_costs(20_000_000, "filer", "filer", RATES)
    assert costs["buyer_total_pkr"] == sum(i["amount_pkr"] for i in costs["buyer_items"])
    assert costs["total_with_taxes_pkr"] == 20_000_000 + costs["buyer_total_pkr"]
    assert costs["seller_item"]["amount_pkr"] > 0


def test_taxation_agent_disclaimer_and_score():
    result = taxation.run({"price_pkr": 20_000_000}, RATES, "Sample")
    assert result["status"] == "Done" and 0 <= result["score"] <= 100
    assert "confirm with a tax adviser" in result["explanation"]


# -------------------------------------------------- Neighbourhood (US-14)
def test_livability_all_close_scores_100():
    index, _ = neighbourhood.compute_livability_index(
        {k: 0 for k in neighbourhood.AMENITY_WEIGHTS})
    assert index == 100


def test_livability_closer_is_higher():
    near, _ = neighbourhood.compute_livability_index(
        {k: 500 for k in neighbourhood.AMENITY_WEIGHTS})
    far, _ = neighbourhood.compute_livability_index(
        {k: 2500 for k in neighbourhood.AMENITY_WEIGHTS})
    assert 0 <= far < near <= 100


def test_livability_missing_amenity_lowest_subscore_no_crash():
    distances = {k: 300 for k in neighbourhood.AMENITY_WEIGHTS}
    del distances["school"]
    index, breakdown = neighbourhood.compute_livability_index(distances)
    assert breakdown["school"]["sub_score"] == 0
    assert index == 75  # all others 100, school weight 0.25 missing


def test_livability_negative_distance_raises():
    with pytest.raises(ValueError):
        neighbourhood.compute_livability_index({"school": -5})


def test_neighbourhood_agent_contract():
    listing = {"amenity_distances_m": {"school": 450, "hospital": 900,
                                       "mosque": 300, "market": 400,
                                       "transport": 350}}
    result = neighbourhood.run(listing)
    assert result["status"] == "Done" and 0 <= result["score"] <= 100
    assert result["details"]["amenities"]["school"]["distance_m"] == 450


# -------------------------------------------------- Orchestrator (US-17)
def _done(agent, score, badge=None):
    details = {"badge": badge} if badge else {}
    return agent_result(agent, "Done", score, "ok", "src", details)


def test_aggregate_uses_available_agents_only():
    results = [
        _done("Property Verification", 95),
        _done("Neighbourhood & Accessibility", 80),
        _done("Dynamic Taxation & Closing Costs", 85),
        unavailable("Developer Reputation"),
    ]
    score, contributors = orchestrator.aggregate_trust_score(results)
    expected = round((95 * .30 + 80 * .15 + 85 * .10) / (.30 + .15 + .10))
    assert score == expected
    assert len(contributors) == 3


def test_aggregate_illegal_caps_score():
    results = [
        _done("Property Verification", 5, badge="Illegal"),
        _done("Neighbourhood & Accessibility", 100),
        _done("Dynamic Taxation & Closing Costs", 100),
    ]
    score, _ = orchestrator.aggregate_trust_score(results)
    assert score <= orchestrator.ILLEGAL_SCORE_CAP


def test_aggregate_all_unavailable_returns_none():
    score, contributors = orchestrator.aggregate_trust_score(
        [unavailable("Developer Reputation"), unavailable("Environmental & Flood Risk")])
    assert score is None and contributors == []


def test_aggregate_ignores_malformed_results():
    results = [{"bogus": True}, "not-a-dict", None,
               _done("Property Verification", 90)]
    score, contributors = orchestrator.aggregate_trust_score(results)
    assert score == 90 and contributors == ["Property Verification"]


# --- Curated LDA aliases (official 803-record import, 31 Dec 2026) ---
_OFFICIAL_FIXTURE = [
    {"scheme_name": "Valencia Town Ph-I-Iv", "status": "Approved", "developer": "Unknown"},
    {"scheme_name": "Wapda Echs Ph-I", "status": "Approved", "developer": "Unknown"},
    {"scheme_name": "Bahria Orchard Phase-II, Housing Scheme", "status": "Illegal", "developer": "Unknown"},
]


def test_alias_valencia_and_wapda_match_approved_records():
    badge, match, sim = match_scheme_name("Valencia Town Housing Scheme", _OFFICIAL_FIXTURE)
    assert badge == "Approved" and match["scheme_name"] == "Valencia Town Ph-I-Iv" and sim == 1.0
    badge, match, _ = match_scheme_name("Wapda Town", _OFFICIAL_FIXTURE)
    assert badge == "Approved" and match["scheme_name"] == "Wapda Echs Ph-I"


def test_alias_bahria_orchard_phase2_matches_illegal_record():
    badge, match, _ = match_scheme_name("Bahria Orchard Phase 2", _OFFICIAL_FIXTURE)
    assert badge == "Illegal"
    assert match["scheme_name"] == "Bahria Orchard Phase-II, Housing Scheme"


def test_no_alias_invented_for_johar_or_model_town():
    for name in ("Johar Town", "Model Town", "Lake City", "Green Valley Heights"):
        badge, _, _ = match_scheme_name(name, _OFFICIAL_FIXTURE)
        assert badge in ("Not Found", "Needs manual review")
