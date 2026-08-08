from flask import Blueprint

eigen_bp = Blueprint(
    "eigen", __name__, template_folder="templates", url_prefix="/eigen"
)

from app.eigen import routes
