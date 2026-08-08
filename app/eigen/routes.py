from flask import render_template, request
from app.eigen import eigen_bp
from app.eigen.logic import eigen_analysis
from app.matrix.logic import parse_matrix_text


@eigen_bp.route("/", methods=["GET", "POST"])
def eigen_home():
    context = {
        "matrix_a_text": request.form.get("matrix_a", ""),
    }

    if request.method == "POST":
        try:
            matrix_a = parse_matrix_text(request.form.get("matrix_a", ""), "Matrix A")
            result, steps = eigen_analysis(matrix_a)

            context["result"] = result
            context["steps"] = steps
            context["success"] = True

        except ValueError as error:
            context["error"] = str(error)
        except Exception:
            context["error"] = "Something went wrong with your input. Please check the values and try again."

    return render_template("eigen/index.html", **context)
