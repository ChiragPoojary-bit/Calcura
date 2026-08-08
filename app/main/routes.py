from flask import render_template
from app.main import main_bp


@main_bp.route("/")
def home():
    """
    Homepage route.

    render_template looks for 'main/index.html' inside this
    blueprint's template folder (app/main/templates/main/index.html).
    """
    return render_template("main/index.html")


@main_bp.route("/calculation")
def calculation():
    """
    Calculation page route showing all available calculators.
    """
    return render_template("main/calculation.html")


@main_bp.route("/about")
def about():
    """
    About Us page detailing tech stack and creators.
    """
    return render_template("main/about.html")
