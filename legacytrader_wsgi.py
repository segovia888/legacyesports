"""Optional WSGI target: legacytrader_wsgi:app.
Set LEGACYTRADER_OWNER_ID to the verified numeric Legacy user id.
Keep the portfolio itself behind independent owner-only authentication.
"""
import os
from flask import request
from flask_login import current_user
from app import app


@app.context_processor
def legacytrader_visibility():
    owner = os.getenv("LEGACYTRADER_OWNER_ID", "").strip()
    return {"show_legacytrader": bool(
        owner.isdecimal() and current_user.is_authenticated
        and str(current_user.id) == owner
    )}


@app.after_request
def private_homepage(response):
    if request.endpoint == "index":
        response.headers["Cache-Control"] = "private, no-store"
        response.vary.add("Cookie")
    return response
