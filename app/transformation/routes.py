from flask import render_template, request
from app.transformation import transformation_bp
from app.transformation.logic import apply_transformation, change_of_basis
from app.matrix.logic import parse_matrix_text
from app.vector.logic import parse_vector_text


@transformation_bp.route("/", methods=["GET", "POST"])
def transformation_home():
    context = {
        "operation": request.form.get("operation", "apply"),
        "matrix_a_text": request.form.get("matrix_a", ""),
        "vector_a_text": request.form.get("vector_a", ""),
        "basis_text": request.form.get("basis", ""),
    }

    if request.method == "POST":
        operation = request.form.get("operation")

        try:
            vector_a = parse_vector_text(request.form.get("vector_a", ""), "Vector v")

            if operation == "apply":
                matrix_a = parse_matrix_text(request.form.get("matrix_a", ""), "Matrix A")
                result, steps = apply_transformation(matrix_a, vector_a)

                context["plot_matrix"] = matrix_a if len(matrix_a) == 2 and len(matrix_a[0]) == 2 else None
                context["plot_vector"] = vector_a if len(vector_a) == 2 else None
                context["plot_result"] = result if len(result) == 2 else None

            elif operation == "basis":
                basis_text = request.form.get("basis", "").strip()
                basis_rows = [row.strip() for row in basis_text.split("\n") if row.strip() != ""]
                basis_vectors = [parse_vector_text(row, "Basis vector") for row in basis_rows]
                result, steps = change_of_basis(basis_vectors, vector_a)

            else:
                raise ValueError("Please choose a valid operation.")

            context["result"] = result
            context["steps"] = steps
            context["success"] = True

        except ValueError as error:
            context["error"] = str(error)
        except Exception:
            context["error"] = "Something went wrong with your input. Please check the values and try again."

    return render_template("transformation/index.html", **context)
