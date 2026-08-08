from flask import render_template, request
from app.determinant import determinant_bp
from app.determinant.logic import determinant, cramers_rule
from app.matrix.logic import parse_matrix_text
from app.vector.logic import parse_vector_text


@determinant_bp.route("/", methods=["GET", "POST"])
def determinant_home():
    context = {
        "operation": request.form.get("operation", "determinant"),
        "matrix_a_text": request.form.get("matrix_a", ""),
        "vector_b_text": request.form.get("vector_b", ""),
    }

    if request.method == "POST":
        operation = request.form.get("operation")

        try:
            matrix_a = parse_matrix_text(request.form.get("matrix_a", ""), "Matrix A")

            if operation == "determinant":
                result, steps = determinant(matrix_a)
                context["result_type"] = "number"
                context["result"] = result

            elif operation == "cramer":
                vector_b = parse_vector_text(request.form.get("vector_b", ""), "Vector b")
                result, steps = cramers_rule(matrix_a, vector_b)
                context["result_type"] = "vector"
                context["result"] = result

            else:
                raise ValueError("Please choose a valid operation.")

            context["steps"] = steps
            context["success"] = True

        except ValueError as error:
            context["error"] = str(error)
        except Exception:
            context["error"] = "Something went wrong with your input. Please check the values and try again."

    return render_template("determinant/index.html", **context)
