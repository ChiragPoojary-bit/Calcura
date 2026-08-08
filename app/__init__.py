from flask import Flask


def create_app():
    """
    Application factory.

    Instead of creating the Flask app as a global variable, we build it
    inside a function. This is called the 'application factory pattern'.

    Why do it this way?
    - It avoids circular imports as the project grows (routes need the
      app, but the app also needs to know about routes).
    - It makes testing easier later (we can create a fresh app for each
      test instead of reusing one global app).
    """
    app = Flask(__name__)
    app.config.from_object("app.config.Config")

    # Register the 'main' blueprint (homepage, navigation, etc.)
    from app.main import main_bp
    app.register_blueprint(main_bp)

    # Register the 'matrix' blueprint (Matrix Studio).
    from app.matrix import matrix_bp
    app.register_blueprint(matrix_bp)

    # Register the 'vector' blueprint (Vector Studio) - imported before
    # equation/determinant/transformation since they reuse its vector parser.
    from app.vector import vector_bp
    app.register_blueprint(vector_bp)

    # Register the 'equation' blueprint (Equation Studio).
    from app.equation import equation_bp
    app.register_blueprint(equation_bp)

    # Register the 'determinant' blueprint (Determinant Studio).
    from app.determinant import determinant_bp
    app.register_blueprint(determinant_bp)

    # Register the 'eigen' blueprint (Eigen Studio).
    from app.eigen import eigen_bp
    app.register_blueprint(eigen_bp)

    # Register the 'transformation' blueprint (Transformation Studio).
    from app.transformation import transformation_bp
    app.register_blueprint(transformation_bp)

    # Redirect any 404 errors (unknown URLs) to the home page
    from flask import redirect, url_for
    @app.errorhandler(404)
    def page_not_found(e):
        return redirect(url_for("main.home"))

    return app
