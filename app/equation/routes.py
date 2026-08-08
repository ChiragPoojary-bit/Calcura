from flask import render_template, request
import sympy as sp
from app.equation import equation_bp
from app.equation.logic import (
    parse_augmented_matrix_text,
    gaussian_elimination,
    gauss_jordan,
)

STATUS_MESSAGES = {
    "no_solution": "This system has no solution (it is inconsistent).",
    "infinite": "This system has infinitely many solutions.",
}


@equation_bp.route("/", methods=["GET", "POST"])
def equation_home():
    context = {
        "operation": request.form.get("operation", "gaussian"),
        "system_text": request.form.get("system", ""),
    }

    if request.method == "POST":
        operation = request.form.get("operation")

        try:
            matrix = parse_augmented_matrix_text(request.form.get("system", ""), "System")
            n_vars = len(matrix[0]) - 1

            if operation == "gaussian":
                solution, steps, status = gaussian_elimination(matrix)
            elif operation == "gauss_jordan":
                solution, steps, status = gauss_jordan(matrix)
            else:
                raise ValueError("Please choose a valid method.")

            context["steps"] = steps
            context["status"] = status
            context["solution"] = solution
            context["status_message"] = STATUS_MESSAGES.get(status)
            context["success"] = True

            # Only offer a visualization for 2-variable systems - that's
            # the only case that maps cleanly onto a 2D graph.
            if n_vars == 2:
                context["plot_equations"] = [
                    [float(v) for v in row] for row in matrix
                ]
                if status == "unique":
                    context["plot_solution"] = [float(sp.sympify(v)) for v in solution]

        except ValueError as error:
            context["error"] = str(error)
        except Exception:
            context["error"] = "Something went wrong with your input. Please check the values and try again."

    return render_template("equation/index.html", **context)
