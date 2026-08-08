from flask import Blueprint

equation_bp = Blueprint(
    "equation", __name__, template_folder="templates", url_prefix="/equation"
)

from app.equation import routes
