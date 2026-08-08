from flask import Blueprint

# Every studio follows this exact same pattern: a Blueprint with its
# own url_prefix, its own templates folder, and its own routes file.
# Once you understand this file, you understand all six studios.
matrix_bp = Blueprint(
    "matrix", __name__, template_folder="templates", url_prefix="/matrix"
)

from app.matrix import routes
