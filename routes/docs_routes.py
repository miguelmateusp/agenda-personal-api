import os

from flask import Blueprint, send_from_directory

STATIC_DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "docs")

docs_bp = Blueprint("docs", __name__)


@docs_bp.get("/api/docs")
def swagger_ui():
    return send_from_directory(STATIC_DOCS_DIR, "index.html")


@docs_bp.get("/api/docs/openapi.yaml")
def openapi_spec():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    return send_from_directory(base_dir, "openapi.yaml")
