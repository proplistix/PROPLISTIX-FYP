"""PROPLISTIX Phase 2 prototype API (FastAPI).

Run:  uvicorn app.main:app --reload --port 8000   (from backend/)
Docs: http://localhost:8000/docs
"""

import json
import os
import time
from collections import defaultdict

from fastapi import Depends, FastAPI, Header, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from . import db, seed_data, security
from .agents import orchestrator

app = FastAPI(title="PROPLISTIX API (Phase 2 Prototype)", version="0.2.0")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"],
)

# Login rate limiting: 5 failed attempts / 15 minutes (US-02 criteria).
_failed_logins = defaultdict(list)


@app.on_event("startup")
def _startup():
    db.init_db()


class RegisterIn(BaseModel):
    full_name: str
    email: str
    password: str
    confirm_password: str | None = None


class LoginIn(BaseModel):
    email: str
    password: str


class VerificationIn(BaseModel):
    buyer_filer_status: str = "filer"
    seller_filer_status: str = "filer"


def current_user(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Login required")
    try:
        payload = security.decode_access_token(authorization[7:])
    except Exception:
        raise HTTPException(401, "Invalid or expired token")
    conn = db.connect()
    try:
        row = conn.execute(
            "SELECT id, full_name, email, role FROM users WHERE id = ?",
            (payload["sub"],),
        ).fetchone()
    finally:
        conn.close()
    if row is None:
        raise HTTPException(401, "User not found")
    return dict(row)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "PROPLISTIX prototype API", "version": "0.2.0"}


# ---------------------------------------------------------------- auth
@app.post("/api/auth/register", status_code=201)
def register(body: RegisterIn):
    errors = security.validate_registration(
        body.full_name, body.email, body.password, body.confirm_password)
    if errors:
        raise HTTPException(422, {"field_errors": errors})
    conn = db.connect()
    try:
        existing = conn.execute(
            "SELECT id FROM users WHERE email = ?", (body.email.strip().lower(),)
        ).fetchone()
        if existing:
            raise HTTPException(409, "An account with this email already exists")
        cur = conn.execute(
            "INSERT INTO users (full_name, email, password_hash, role) VALUES (?,?,?,?)",
            (body.full_name.strip(), body.email.strip().lower(),
             security.hash_password(body.password), "Buyer"),
        )
        conn.commit()
        user_id = cur.lastrowid
    finally:
        conn.close()
    return {"message": "Account created successfully", "user_id": user_id}


@app.post("/api/auth/login")
def login(body: LoginIn):
    email = body.email.strip().lower()
    now = time.time()
    attempts = [t for t in _failed_logins[email] if now - t < 15 * 60]
    _failed_logins[email] = attempts
    if len(attempts) >= 5:
        raise HTTPException(429, "Too many failed attempts. Try again in 15 minutes.")
    conn = db.connect()
    try:
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    finally:
        conn.close()
    if row is None or not security.verify_password(body.password, row["password_hash"]):
        _failed_logins[email].append(now)
        raise HTTPException(401, "Invalid credentials. Please enter valid credentials.")
    _failed_logins.pop(email, None)
    token = security.create_access_token(row["id"], row["email"], row["role"])
    return {
        "access_token": token, "token_type": "bearer",
        "user": {"id": row["id"], "full_name": row["full_name"],
                 "email": row["email"], "role": row["role"]},
    }


@app.get("/api/auth/me")
def me(user=Depends(current_user)):
    return user


# ------------------------------------------------------------ listings
@app.get("/api/listings")
def list_listings(
    q: str | None = None,
    area: str | None = None,
    min_price: int | None = None,
    max_price: int | None = None,
    min_size_marla: float | None = None,
    max_size_marla: float | None = None,
    property_type: str | None = None,
    bedrooms: int | None = None,
    sort: str = Query("newest", pattern="^(newest|price_asc|price_desc|size_desc)$"),
    page: int = 1,
    page_size: int = 20,
):
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(422, "Minimum price cannot be greater than maximum price")
    clauses, params = [], []
    if q:
        clauses.append("(title LIKE ? OR area LIKE ? OR scheme_name LIKE ?)")
        params += [f"%{q}%"] * 3
    if area:
        clauses.append("area = ?"); params.append(area)
    if min_price is not None:
        clauses.append("price_pkr >= ?"); params.append(min_price)
    if max_price is not None:
        clauses.append("price_pkr <= ?"); params.append(max_price)
    if min_size_marla is not None:
        clauses.append("size_marla >= ?"); params.append(min_size_marla)
    if max_size_marla is not None:
        clauses.append("size_marla <= ?"); params.append(max_size_marla)
    if property_type:
        clauses.append("property_type = ?"); params.append(property_type)
    if bedrooms is not None:
        clauses.append("bedrooms >= ?"); params.append(bedrooms)
    where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
    order = {
        "newest": "posted_on DESC", "price_asc": "price_pkr ASC",
        "price_desc": "price_pkr DESC", "size_desc": "size_marla DESC",
    }[sort]
    conn = db.connect()
    try:
        total = conn.execute(
            f"SELECT COUNT(*) FROM listings {where}", params).fetchone()[0]
        rows = conn.execute(
            f"SELECT * FROM listings {where} ORDER BY {order} LIMIT ? OFFSET ?",
            params + [page_size, (page - 1) * page_size],
        ).fetchall()
    finally:
        conn.close()
    return {
        "total": total, "page": page, "page_size": page_size,
        "listings": [db.listing_row_to_dict(r) for r in rows],
        "data_note": "Demo seed listings (prototype) — not live portal data.",
    }


@app.get("/api/listings/{listing_id}")
def get_listing(listing_id: int):
    conn = db.connect()
    try:
        row = conn.execute(
            "SELECT * FROM listings WHERE id = ?", (listing_id,)).fetchone()
    finally:
        conn.close()
    if row is None:
        raise HTTPException(404, "Listing not found")
    return db.listing_row_to_dict(row)


@app.get("/api/areas")
def areas():
    conn = db.connect()
    try:
        rows = conn.execute(
            "SELECT DISTINCT area FROM listings ORDER BY area").fetchall()
    finally:
        conn.close()
    return {"areas": [r["area"] for r in rows]}


# ------------------------------------------------------- saved / favourites
@app.post("/api/listings/{listing_id}/save")
def toggle_saved(listing_id: int, user=Depends(current_user)):
    conn = db.connect()
    try:
        if conn.execute("SELECT id FROM listings WHERE id = ?",
                        (listing_id,)).fetchone() is None:
            raise HTTPException(404, "Listing not found")
        existing = conn.execute(
            "SELECT 1 FROM saved_properties WHERE user_id = ? AND listing_id = ?",
            (user["id"], listing_id)).fetchone()
        if existing:
            conn.execute(
                "DELETE FROM saved_properties WHERE user_id = ? AND listing_id = ?",
                (user["id"], listing_id))
            saved = False
        else:
            conn.execute(
                "INSERT INTO saved_properties (user_id, listing_id) VALUES (?,?)",
                (user["id"], listing_id))
            saved = True
        conn.commit()
    finally:
        conn.close()
    return {"listing_id": listing_id, "saved": saved}


@app.get("/api/me/saved")
def saved_listings(user=Depends(current_user)):
    conn = db.connect()
    try:
        rows = conn.execute(
            """SELECT l.* FROM listings l
               JOIN saved_properties s ON s.listing_id = l.id
               WHERE s.user_id = ? ORDER BY s.saved_at DESC""",
            (user["id"],)).fetchall()
    finally:
        conn.close()
    return {"listings": [db.listing_row_to_dict(r) for r in rows]}


# ---------------------------------------------------------- verification
@app.post("/api/listings/{listing_id}/verification")
async def verification_report(listing_id: int, body: VerificationIn,
                              user=Depends(current_user)):
    if body.buyer_filer_status not in ("filer", "non_filer") or \
            body.seller_filer_status not in ("filer", "non_filer"):
        raise HTTPException(422, "filer status must be 'filer' or 'non_filer'")
    conn = db.connect()
    try:
        row = conn.execute(
            "SELECT * FROM listings WHERE id = ?", (listing_id,)).fetchone()
        if row is None:
            raise HTTPException(404, "Listing not found")
        listing = db.listing_row_to_dict(row)
        schemes = [dict(r) for r in conn.execute(
            "SELECT scheme_name, status, developer FROM lda_schemes").fetchall()]
        tax_rates = [dict(r) for r in conn.execute(
            "SELECT tax_name, rate, applies_to FROM tax_rates").fetchall()]
    finally:
        conn.close()

    report = await orchestrator.generate_report(
        listing, schemes, seed_data.load_lda_schemes()[1], tax_rates,
        seed_data.TAX_FINANCE_ACT_YEAR,
        body.buyer_filer_status, body.seller_filer_status,
    )
    if report["trust_valuation_score"] is None:
        raise HTTPException(503, "Verification unavailable: no agent responded.")

    conn = db.connect()
    try:
        cur = conn.execute(
            """INSERT INTO verification_reports
               (user_id, listing_id, trust_valuation_score, report_json)
               VALUES (?,?,?,?)""",
            (user["id"], listing_id, report["trust_valuation_score"],
             json.dumps(report)),
        )
        conn.commit()
        report["report_id"] = cur.lastrowid
    finally:
        conn.close()
    report["listing"] = listing
    return report


@app.get("/api/lda-schemes")
def lda_schemes():
    conn = db.connect()
    try:
        rows = conn.execute(
            "SELECT scheme_name, status, developer, list_date FROM lda_schemes "
            "ORDER BY status, scheme_name").fetchall()
    finally:
        conn.close()
    return {"schemes": [dict(r) for r in rows],
            "data_source": seed_data.load_lda_schemes()[1]}


@app.get("/api/tax-rates")
def tax_rates():
    conn = db.connect()
    try:
        rows = conn.execute(
            "SELECT tax_name, rate, applies_to, finance_act_year FROM tax_rates"
        ).fetchall()
    finally:
        conn.close()
    return {"rates": [dict(r) for r in rows],
            "disclaimer": "Estimates only; confirm with a tax adviser."}


# ------------------------------------------------- serve built frontend
_FRONTEND_DIST = os.path.join(os.path.dirname(__file__), "..", "..", "frontend", "dist")
if os.path.isdir(_FRONTEND_DIST):
    app.mount("/assets", StaticFiles(directory=os.path.join(_FRONTEND_DIST, "assets")),
              name="assets")

    @app.get("/{full_path:path}")
    def spa(full_path: str):
        return FileResponse(os.path.join(_FRONTEND_DIST, "index.html"))
