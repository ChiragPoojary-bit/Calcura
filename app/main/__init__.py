from flask import Blueprint

# A Blueprint is a self-contained group of routes and templates.
# 'main' handles the site shell: homepage and any non-module pages.
#
# template_folder="templates" tells Flask to also look inside
# app/main/templates/ for this blueprint's templates.
main_bp = Blueprint("main", __name__, template_folder="templates")

# Imported at the bottom to avoid a circular import: routes.py needs
# main_bp to already exist before it can attach routes to it.
from app.main import routes
