from flask import render_template, request
from app.matrix import matrix_bp
from app.matrix.logic import (
    parse_matrix_text,
    add_matrices,
    subtract_matrices,
    multiply_matrices,
    scalar_multiply,
    transpose_matrix,
    trace_matrix,
    rank_matrix,
    check_symmetric,
)

# Maps each operation to its logic function and the shape of its result,
# so the route below doesn't need a long if/elif chain to decide how to
# display the answer.
RESULT_TYPES = {
    "add": "matrix",
    "subtract": "matrix",
    "multiply": "matrix",
    "scalar": "matrix",
    "transpose": "matrix",
    "trace": "number",
    "rank": "number",
    "symmetric": "boolean",
}


@matrix_bp.route("/", methods=["GET", "POST"])
def matrix_home():
    """
    Single route for the whole studio: GET shows an empty form,
    POST computes a result and re-renders the same page with the
    steps and result filled in.
    """
    context = {
        "operation": request.form.get("operation", "add"),
        "matrix_a_text": request.form.get("matrix_a", ""),
        "matrix_b_text": request.form.get("matrix_b", ""),
        "scalar_value": request.form.get("scalar", ""),
    }

    if request.method == "POST":
        operation = request.form.get("operation")

        try:
            matrix_a = parse_matrix_text(request.form.get("matrix_a", ""), "Matrix A")

            if operation in ("add", "subtract", "multiply"):
                matrix_b = parse_matrix_text(request.form.get("matrix_b", ""), "Matrix B")

            if operation == "add":
                result, steps = add_matrices(matrix_a, matrix_b)
            elif operation == "subtract":
                result, steps = subtract_matrices(matrix_a, matrix_b)
            elif operation == "multiply":
                result, steps = multiply_matrices(matrix_a, matrix_b)
            elif operation == "scalar":
                scalar_text = request.form.get("scalar", "").strip()
                if scalar_text == "":
                    raise ValueError("Please enter a scalar value.")
                try:
                    scalar = float(scalar_text)
                except ValueError:
                    raise ValueError(f"'{scalar_text}' is not a valid number for the scalar.")
                result, steps = scalar_multiply(matrix_a, scalar)
            elif operation == "transpose":
                result, steps = transpose_matrix(matrix_a)
            elif operation == "trace":
                result, steps = trace_matrix(matrix_a)
            elif operation == "rank":
                result, steps = rank_matrix(matrix_a)
            elif operation == "symmetric":
                result, steps = check_symmetric(matrix_a)
            else:
                raise ValueError("Please choose a valid operation.")

            context["result"] = result
            context["result_type"] = RESULT_TYPES.get(operation)
            context["steps"] = steps
            context["matrix_a"] = matrix_a
            context["success"] = True

        except ValueError as error:
            # Validation errors (bad input, mismatched sizes, etc.) -
            # these have friendly, specific messages.
            context["error"] = str(error)
        except Exception:
            # Anything unexpected - never show a raw crash to the user.
            context["error"] = "Something went wrong with your input. Please check the values and try again."

    return render_template("matrix/index.html", **context)
