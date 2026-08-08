from flask import Blueprint

determinant_bp = Blueprint(
    "determinant", __name__, template_folder="templates", url_prefix="/determinant"
)

from app.determinant import routes
