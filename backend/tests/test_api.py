"""Auth validation unit tests (US-01) + API integration tests."""

import os
import tempfile

import pytest
from fastapi.testclient import TestClient

# Isolated throwaway database for the test run.
os.environ["PROPLISTIX_DB"] = os.path.join(
    tempfile.mkdtemp(prefix="proplistix-test-"), "test.db")

from app import db, security  # noqa: E402
from app.main import app  # noqa: E402

db.init_db()
client = TestClient(app)

USER = {
    "full_name": "Test Buyer",
    "email": "buyer@example.com",
    "password": "Passw0rd!",
    "confirm_password": "Passw0rd!",
}


# ------------------------------------------------- validation (US-01)
def test_validate_registration_valid():
    assert security.validate_registration(
        "Test Buyer", "user@example.com", "Passw0rd!", "Passw0rd!") == {}


@pytest.mark.parametrize("name,email,password,field", [
    ("", "user@example.com", "Passw0rd!", "full_name"),
    ("Ab", "user@example.com", "Passw0rd!", "full_name"),
    ("Test Buyer", "user@", "Passw0rd!", "email"),
    ("Test Buyer", "", "Passw0rd!", "email"),
    ("Test Buyer", "user@example.com", "password1!", "password"),   # no uppercase
    ("Test Buyer", "user@example.com", "Password!", "password"),    # no digit
    ("Test Buyer", "user@example.com", "Passw0rd", "password"),     # no special
    ("Test Buyer", "user@example.com", "Pa1!", "password"),         # too short
    ("Test Buyer", "user@example.com", "Passw0rd!" + "x" * 15, "password"),  # >20
])
def test_validate_registration_invalid(name, email, password, field):
    errors = security.validate_registration(name, email, password, password)
    assert field in errors


def test_validate_registration_password_mismatch():
    errors = security.validate_registration(
        "Test Buyer", "user@example.com", "Passw0rd!", "Passw0rd?")
    assert "confirm_password" in errors


def test_password_hashing_roundtrip():
    hashed = security.hash_password("Passw0rd!")
    assert hashed != "Passw0rd!"
    assert security.verify_password("Passw0rd!", hashed)
    assert not security.verify_password("Wrong1!", hashed)


# ------------------------------------------------------- integration
@pytest.fixture(scope="module")
def auth_headers():
    r = client.post("/api/auth/register", json=USER)
    assert r.status_code == 201, r.text
    r = client.post("/api/auth/login",
                    json={"email": USER["email"], "password": USER["password"]})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200 and r.json()["status"] == "ok"


def test_register_duplicate_email_rejected(auth_headers):
    r = client.post("/api/auth/register", json=USER)
    assert r.status_code == 409
    assert "already exists" in r.json()["detail"]


def test_register_invalid_returns_field_errors():
    r = client.post("/api/auth/register", json={
        "full_name": "", "email": "bad", "password": "weak",
        "confirm_password": "weak"})
    assert r.status_code == 422
    assert "field_errors" in r.json()["detail"]


def test_login_wrong_password():
    r = client.post("/api/auth/login",
                    json={"email": USER["email"], "password": "Wrong1!"})
    assert r.status_code == 401
    assert "Invalid credentials" in r.json()["detail"]


def test_listings_seeded_and_filterable():
    r = client.get("/api/listings")
    assert r.status_code == 200
    assert r.json()["total"] == 12
    r = client.get("/api/listings", params={"area": "Johar Town"})
    assert r.json()["total"] == 2
    r = client.get("/api/listings", params={"property_type": "Plot",
                                            "max_price": 10000000})
    assert all(l["property_type"] == "Plot" and l["price_pkr"] <= 10000000
               for l in r.json()["listings"])


def test_listings_invalid_price_range():
    r = client.get("/api/listings",
                   params={"min_price": 5000000, "max_price": 1000000})
    assert r.status_code == 422


def test_listing_details_and_404():
    assert client.get("/api/listings/1").status_code == 200
    assert client.get("/api/listings/9999").status_code == 404


def test_verification_requires_login():
    r = client.post("/api/listings/1/verification", json={})
    assert r.status_code == 401


def test_verification_report_partial_trust_score(auth_headers):
    r = client.post("/api/listings/1/verification", json={},
                    headers=auth_headers)
    assert r.status_code == 200, r.text
    report = r.json()
    assert report["is_partial"] is True
    assert len(report["contributing_agents"]) == 3
    assert len(report["unavailable_agents"]) == 5
    assert 0 <= report["trust_valuation_score"] <= 100
    badges = {a["agent"]: a for a in report["agent_results"]}
    assert badges["Property Verification"]["details"]["badge"] == "Approved"


def test_verification_report_illegal_listing(auth_headers):
    listings = client.get("/api/listings", params={"q": "Sajid"}).json()["listings"]
    assert len(listings) == 1
    r = client.post(f"/api/listings/{listings[0]['id']}/verification",
                    json={"buyer_filer_status": "non_filer"},
                    headers=auth_headers)
    report = r.json()
    pv = next(a for a in report["agent_results"]
              if a["agent"] == "Property Verification")
    assert pv["details"]["badge"] == "Illegal"
    assert report["trust_valuation_score"] <= 39


def test_saved_properties_toggle(auth_headers):
    r = client.post("/api/listings/2/save", headers=auth_headers)
    assert r.json() == {"listing_id": 2, "saved": True}
    saved = client.get("/api/me/saved", headers=auth_headers).json()["listings"]
    assert [l["id"] for l in saved] == [2]
    r = client.post("/api/listings/2/save", headers=auth_headers)
    assert r.json()["saved"] is False
