"""Vercel serverless entrypoint: exposes the FastAPI app.

Demo database lives in /tmp (ephemeral) and is reseeded on cold start.
"""
import os
import sys

os.environ.setdefault("PROPLISTIX_DB", "/tmp/proplistix.db")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

from app.main import app  # noqa: E402
from app import db  # noqa: E402

db.init_db()
