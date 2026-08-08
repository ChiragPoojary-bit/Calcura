from flask import Blueprint

transformation_bp = Blueprint(
    "transformation", __name__, template_folder="templates", url_prefix="/transformation"
)

from app.transformation import routes
