from flask import render_template, request
from app.vector import vector_bp
from app.vector.logic import (
    parse_vector_text,
    vector_add,
    vector_subtract,
    scalar_multiply_vector,
    dot_product,
    cross_product,
    magnitude,
    normalize,
)

RESULT_TYPES = {
    "add": "vector",
    "subtract": "vector",
    "scalar": "vector",
    "cross": "vector",
    "dot": "number",
    "magnitude": "number",
    "normalize": "vector",
}

NEEDS_VECTOR_B = {"add", "subtract", "dot", "cross"}


@vector_bp.route("/", methods=["GET", "POST"])
def vector_home():
    context = {
        "operation": request.form.get("operation", "add"),
        "vector_a_text": request.form.get("vector_a", ""),
        "vector_b_text": request.form.get("vector_b", ""),
        "scalar_value": request.form.get("scalar", ""),
    }

    if request.method == "POST":
        operation = request.form.get("operation")

        try:
            vector_a = parse_vector_text(request.form.get("vector_a", ""), "Vector A")

            if operation in NEEDS_VECTOR_B:
                vector_b = parse_vector_text(request.form.get("vector_b", ""), "Vector B")

            if operation == "add":
                result, steps = vector_add(vector_a, vector_b)
            elif operation == "subtract":
                result, steps = vector_subtract(vector_a, vector_b)
            elif operation == "scalar":
                scalar_text = request.form.get("scalar", "").strip()
                if scalar_text == "":
                    raise ValueError("Please enter a scalar value.")
                try:
                    scalar = float(scalar_text)
                except ValueError:
                    raise ValueError(f"'{scalar_text}' is not a valid number for the scalar.")
                result, steps = scalar_multiply_vector(vector_a, scalar)
            elif operation == "dot":
                result, steps = dot_product(vector_a, vector_b)
            elif operation == "cross":
                result, steps = cross_product(vector_a, vector_b)
            elif operation == "magnitude":
                result, steps = magnitude(vector_a)
            elif operation == "normalize":
                result, steps = normalize(vector_a)
            else:
                raise ValueError("Please choose a valid operation.")

            context["result"] = result
            context["result_type"] = RESULT_TYPES.get(operation)
            context["steps"] = steps
            context["vector_a"] = vector_a
            context["success"] = True

            # 2D visualization only makes sense for 2-component vectors,
            # and only for operations that produce/involve a 2D result.
            if len(vector_a) == 2 and operation in ("add", "subtract", "scalar", "normalize", "magnitude"):
                context["plot_vector_a"] = vector_a
                if operation in ("add", "subtract") and len(vector_b) == 2:
                    context["plot_vector_b"] = vector_b
                    context["plot_result"] = result
                elif operation in ("scalar", "normalize"):
                    context["plot_result"] = result

        except ValueError as error:
            context["error"] = str(error)
        except Exception:
            context["error"] = "Something went wrong with your input. Please check the values and try again."

    return render_template("vector/index.html", **context)
