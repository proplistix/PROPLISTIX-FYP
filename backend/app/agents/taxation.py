"""Dynamic Taxation & Closing Costs Agent (EP-11 / US-16).

Calculates withholding taxes (Income Tax Ordinance Sections 236C and
236K) plus other configured closing costs from a rates table, so an
administrator can update rates when a new Finance Act is announced
(NFR-M1) instead of rates being hard-coded.
"""

from .base import agent_result

AGENT_NAME = "Dynamic Taxation & Closing Costs"
DISCLAIMER = "Estimates only; confirm with a tax adviser."


def _rate(rates, applies_to):
    for r in rates:
        if r["applies_to"] == applies_to:
            return r
    raise ValueError(f"No tax rate configured for '{applies_to}'")


def calculate_withholding_tax(value_pkr, section, filer_status, rates):
    """Advance tax for one section ('236K' purchase / '236C' sale).

    Raises ValueError for negative values or unknown filer status
    (SRS unit test plan, US-16).
    """
    if value_pkr is None or value_pkr < 0:
        raise ValueError("property value cannot be negative")
    if filer_status not in ("filer", "non_filer"):
        raise ValueError("filer_status must be 'filer' or 'non_filer'")
    if section == "236K":
        key = "buyer_filer" if filer_status == "filer" else "buyer_non_filer"
    elif section == "236C":
        key = "seller_filer" if filer_status == "filer" else "seller_non_filer"
    else:
        raise ValueError("section must be '236C' or '236K'")
    rate = _rate(rates, key)
    return {
        "tax_name": rate["tax_name"],
        "rate": rate["rate"],
        "amount_pkr": round(value_pkr * rate["rate"]),
    }


def calculate_closing_costs(value_pkr, buyer_filer_status, seller_filer_status, rates):
    if value_pkr is None or value_pkr < 0:
        raise ValueError("property value cannot be negative")
    buyer_items = [calculate_withholding_tax(value_pkr, "236K", buyer_filer_status, rates)]
    for r in rates:
        if r["applies_to"].startswith("buyer_all"):
            buyer_items.append({
                "tax_name": r["tax_name"],
                "rate": r["rate"],
                "amount_pkr": round(value_pkr * r["rate"]),
            })
    seller_item = calculate_withholding_tax(value_pkr, "236C", seller_filer_status, rates)
    buyer_total = sum(i["amount_pkr"] for i in buyer_items)
    return {
        "buyer_items": buyer_items,
        "buyer_total_pkr": buyer_total,
        "seller_item": seller_item,
        "total_with_taxes_pkr": value_pkr + buyer_total,
    }


def run(listing, rates, finance_act_year, buyer_filer_status="filer",
        seller_filer_status="filer"):
    value = listing["price_pkr"]
    costs = calculate_closing_costs(value, buyer_filer_status, seller_filer_status, rates)
    buyer_pct = (costs["buyer_total_pkr"] / value * 100) if value else 0
    # Transparent scoring: lower closing-cost burden -> higher score.
    # 0% costs = 100, ~12.5% (non-filer sample) ≈ 62.
    score = max(0, min(100, round(100 - buyer_pct * 3)))
    explanation = (
        f"As a {'filer' if buyer_filer_status == 'filer' else 'non-filer'} buyer, "
        f"estimated taxes and closing costs are PKR {costs['buyer_total_pkr']:,} "
        f"({buyer_pct:.1f}% of the price), taking the total to "
        f"PKR {costs['total_with_taxes_pkr']:,}. The seller's advance tax under "
        f"Section 236C is estimated separately at PKR {costs['seller_item']['amount_pkr']:,}. "
        + DISCLAIMER
    )
    return agent_result(
        agent=AGENT_NAME,
        status="Done",
        score=score,
        explanation=explanation,
        data_source=f"Configurable tax-rates table — {finance_act_year}",
        details={
            **costs,
            "buyer_filer_status": buyer_filer_status,
            "seller_filer_status": seller_filer_status,
            "finance_act_year": finance_act_year,
            "disclaimer": DISCLAIMER,
        },
    )
