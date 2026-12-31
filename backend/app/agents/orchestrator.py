"""Master Orchestration Agent (EP-12 / US-17).

Runs the worker agents concurrently, applies a per-agent timeout, marks
failed/timed-out agents "Unavailable" instead of failing the whole
report (NFR-R1), and aggregates a Trust & Valuation Score from the
agents that did respond, stating which ones contributed.

Phase 2 prototype: 3 of 8 worker agents are implemented. The other
five are reported as Unavailable, which the SRS explicitly allows.
"""

import asyncio

from . import neighbourhood, property_verification, taxation
from .base import unavailable

AGENT_TIMEOUT_SECONDS = 20

# Relative weights in the Trust & Valuation Score (configurable in the
# full system, NFR-M1). Weights are renormalised over available agents.
AGENT_WEIGHTS = {
    "Property Verification": 0.30,
    "Developer Reputation": 0.10,
    "Duplicate Listing Detector": 0.05,
    "Environmental & Flood Risk": 0.10,
    "Shariah-Compliance Validator": 0.05,
    "Neighbourhood & Accessibility": 0.15,
    "Hyper-Local Price Predictor": 0.15,
    "Dynamic Taxation & Closing Costs": 0.10,
}

UNIMPLEMENTED_AGENTS = [
    "Developer Reputation",
    "Duplicate Listing Detector",
    "Environmental & Flood Risk",
    "Shariah-Compliance Validator",
    "Hyper-Local Price Predictor",
]

ILLEGAL_SCORE_CAP = 39  # an Illegal LDA badge caps the overall score


def aggregate_trust_score(results):
    """Weighted score from Done agents only.

    Returns (score_or_None, contributing_agent_names). Malformed results
    are ignored; if no agent contributed, score is None (the caller
    returns an error message rather than crashing — SRS test plan US-17).
    """
    weighted, total_weight, contributors = 0.0, 0.0, []
    illegal = False
    for r in results:
        if not isinstance(r, dict):
            continue
        if r.get("status") != "Done" or not isinstance(r.get("score"), (int, float)):
            continue
        weight = AGENT_WEIGHTS.get(r.get("agent"), 0.05)
        weighted += r["score"] * weight
        total_weight += weight
        contributors.append(r["agent"])
        if (r.get("details") or {}).get("badge") == "Illegal":
            illegal = True
    if total_weight == 0:
        return None, []
    score = round(weighted / total_weight)
    if illegal:
        score = min(score, ILLEGAL_SCORE_CAP)
    return score, contributors


async def _run_one(name, fn):
    try:
        return await asyncio.wait_for(asyncio.to_thread(fn), AGENT_TIMEOUT_SECONDS)
    except Exception as exc:  # timeout or agent failure -> partial report
        return unavailable(name, f"Agent unavailable: {exc.__class__.__name__}")


async def generate_report(listing, schemes, lda_data_source, tax_rates,
                          finance_act_year, buyer_filer_status="filer",
                          seller_filer_status="filer"):
    tasks = [
        _run_one(
            property_verification.AGENT_NAME,
            lambda: property_verification.run(listing, schemes, lda_data_source),
        ),
        _run_one(
            neighbourhood.AGENT_NAME,
            lambda: neighbourhood.run(listing),
        ),
        _run_one(
            taxation.AGENT_NAME,
            lambda: taxation.run(listing, tax_rates, finance_act_year,
                                 buyer_filer_status, seller_filer_status),
        ),
    ]
    results = list(await asyncio.gather(*tasks))
    results += [
        unavailable(name, "Not yet implemented in the Phase 2 prototype "
                          "(planned for Sprints 3–5).")
        for name in UNIMPLEMENTED_AGENTS
    ]
    score, contributors = aggregate_trust_score(results)
    return {
        "listing_id": listing["id"],
        "trust_valuation_score": score,
        "is_partial": len(contributors) < 8,
        "contributing_agents": contributors,
        "unavailable_agents": [r["agent"] for r in results if r["status"] != "Done"],
        "agent_results": results,
        "disclaimer": (
            "Decision support only — not legal, financial or religious advice. "
            "Prototype report based on sample data and "
            f"{len(contributors)} of 8 agents."
        ),
    }
