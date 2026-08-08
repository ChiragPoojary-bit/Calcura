from flask import Blueprint

vector_bp = Blueprint(
    "vector", __name__, template_folder="templates", url_prefix="/vector"
)

from app.vector import routes
