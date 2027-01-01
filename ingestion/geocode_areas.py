"""Geocode listing areas to coordinates via OpenStreetMap Nominatim.

Portals do not expose exact plot coordinates; area-centroid precision is
the honest level (labelled in each record as location_precision).
Nominatim usage policy: <=1 request/second, identifying user agent.
Usage: python3 ingestion/geocode_areas.py [data_file.json]
"""
import json, os, sys, time, urllib.parse, urllib.request

def geocode(area):
    q = urllib.parse.quote(f"{area}, Lahore, Pakistan")
    req = urllib.request.Request(
        f"https://nominatim.openstreetmap.org/search?q={q}&format=json&limit=1",
        headers={"User-Agent": "PROPLISTIX-FYP research (student project)"})
    res = json.load(urllib.request.urlopen(req, timeout=20))
    return (float(res[0]["lat"]), float(res[0]["lon"])) if res else None

def main(path):
    with open(path, encoding="utf-8") as fh:
        payload = json.load(fh)
    cache = {}
    for rec in payload.get("records", []):
        area = rec.get("area")
        if area not in cache:
            cache[area] = geocode(area) if area else None
            time.sleep(1.1)
        coords = cache[area]
        rec["latitude"] = coords[0] if coords else None
        rec["longitude"] = coords[1] if coords else None
        rec["location_precision"] = (
            "area_centroid (OpenStreetMap Nominatim)" if coords else None)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
    done = sum(1 for r in payload["records"] if r["latitude"])
    print(f"geocoded {done}/{len(payload['records'])} in {path}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(__file__), "data", "graana_listings.json"))
