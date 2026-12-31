"""Neighbourhood & Accessibility Analyst (EP-09 / US-14).

Computes a Livability Index (0-100) from distances to the nearest
school, hospital, mosque, market and public-transport stop.

Data source seam: `get_amenity_distances()` currently returns the seeded
sample distances stored on the listing. In the full system this function
will query the OpenStreetMap Overpass API and cache results in PostGIS
(NFR-P5); the scoring function below will not change.
"""

from .base import agent_result

AGENT_NAME = "Neighbourhood & Accessibility"

AMENITY_WEIGHTS = {
    "school": 0.25,
    "hospital": 0.25,
    "mosque": 0.15,
    "market": 0.20,
    "transport": 0.15,
}
AMENITY_LABELS = {
    "school": "School",
    "hospital": "Hospital",
    "mosque": "Mosque",
    "market": "Market",
    "transport": "Public transport",
}
FULL_SCORE_WITHIN_M = 300    # amenity this close (or closer) scores 100
ZERO_SCORE_AT_M = 3000       # amenity this far (or farther) scores 0


def _sub_score(distance_m):
    if distance_m is None:
        return 0.0
    if distance_m < 0:
        raise ValueError("distance cannot be negative")
    if distance_m <= FULL_SCORE_WITHIN_M:
        return 100.0
    if distance_m >= ZERO_SCORE_AT_M:
        return 0.0
    span = ZERO_SCORE_AT_M - FULL_SCORE_WITHIN_M
    return round(100 * (1 - (distance_m - FULL_SCORE_WITHIN_M) / span), 1)


def compute_livability_index(distances_m):
    """Weighted 0-100 index. Missing amenity -> lowest sub-score (0),
    negative distance -> ValueError (SRS unit test plan, US-14)."""
    total = 0.0
    breakdown = {}
    for amenity, weight in AMENITY_WEIGHTS.items():
        distance = distances_m.get(amenity) if distances_m else None
        sub = _sub_score(distance)
        breakdown[amenity] = {
            "label": AMENITY_LABELS[amenity],
            "distance_m": distance,
            "sub_score": sub,
            "weight": weight,
        }
        total += sub * weight
    return round(total), breakdown


def get_amenity_distances(listing):
    """Prototype: seeded sample distances.

    TODO (Sprint 2): replace with OpenStreetMap Overpass query around
    listing latitude/longitude, cached in PostGIS.
    """
    return listing.get("amenity_distances_m") or {}


def run(listing):
    distances = get_amenity_distances(listing)
    index, breakdown = compute_livability_index(distances)
    nearest = min(
        (b for b in breakdown.values() if b["distance_m"] is not None),
        key=lambda b: b["distance_m"], default=None,
    )
    farthest = max(
        (b for b in breakdown.values() if b["distance_m"] is not None),
        key=lambda b: b["distance_m"], default=None,
    )
    explanation = f"Livability Index {index}/100 based on distances to nearby amenities."
    if nearest and farthest:
        explanation += (
            f" Closest: {nearest['label'].lower()} at {nearest['distance_m']} m. "
            f"Farthest: {farthest['label'].lower()} at {farthest['distance_m']} m."
        )
    return agent_result(
        agent=AGENT_NAME,
        status="Done",
        score=index,
        explanation=explanation,
        data_source=(
            "Seeded sample amenity distances (prototype) — OpenStreetMap "
            "Overpass integration planned for Sprint 2"
        ),
        details={"livability_index": index, "amenities": breakdown},
    )
