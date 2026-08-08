"""
Matrix Studio - mathematical logic.

This file contains ONLY math. No Flask, no HTML, no request handling.
That separation means:
  - These functions can be tested on their own (see tests/test_matrix.py).
  - The same functions could be reused by a different interface later
    (e.g. a command-line version) without any changes.

Every calculation function returns a tuple: (result, steps).
'steps' is a list of dictionaries shaped like:
    {"title": "...", "explanation": "...", "matrix": [[...]] or None}
so the template can render them as a notebook-style walkthrough.
"""

import numpy as np


def parse_matrix_text(text, label="Matrix"):
    """
    Convert user-typed text into a matrix (a list of lists of floats).

    Expected format: one row per line, values separated by commas
    or spaces, e.g.:
        1, 2, 3
        4, 5, 6

    Raises ValueError with a friendly message if the input is invalid.
    """
    text = text.strip()
    if not text:
        raise ValueError(f"{label} cannot be empty.")

    rows = [row.strip() for row in text.split("\n") if row.strip() != ""]
    matrix = []
    expected_cols = None

    for i, row in enumerate(rows):
        # Allow the user to separate values with commas, spaces, or both.
        parts = row.replace(",", " ").split()

        if expected_cols is None:
            expected_cols = len(parts)
        elif len(parts) != expected_cols:
            raise ValueError(
                f"{label}: row {i + 1} has {len(parts)} value(s), but row 1 "
                f"has {expected_cols}. Every row must have the same number "
                f"of columns."
            )

        try:
            values = [float(p) for p in parts]
        except ValueError:
            raise ValueError(
                f"{label}: row {i + 1} contains something that is not a number."
            )

        matrix.append(values)

    return matrix


def _dimensions(matrix):
    return len(matrix), len(matrix[0])


def add_matrices(a, b):
    rows_a, cols_a = _dimensions(a)
    rows_b, cols_b = _dimensions(b)

    if (rows_a, cols_a) != (rows_b, cols_b):
        raise ValueError(
            f"Cannot add matrices: Matrix A is {rows_a}x{cols_a} but Matrix B "
            f"is {rows_b}x{cols_b}. Both matrices must be the same size."
        )

    result = (np.array(a) + np.array(b)).tolist()

    steps = [
        {
            "title": "Step 1: Check dimensions",
            "explanation": (
                f"Matrix A is {rows_a}\u00d7{cols_a} and Matrix B is "
                f"{rows_b}\u00d7{cols_b}. Since they match, addition is possible."
            ),
            "matrix": None,
        },
        {
            "title": "Step 2: Add corresponding elements",
            "explanation": (
                "Each element in the result is the sum of the elements in "
                "the same position in A and B."
            ),
            "matrix": None,
        },
        {"title": "Final Result", "explanation": "A + B =", "matrix": result},
    ]
    return result, steps


def subtract_matrices(a, b):
    rows_a, cols_a = _dimensions(a)
    rows_b, cols_b = _dimensions(b)

    if (rows_a, cols_a) != (rows_b, cols_b):
        raise ValueError(
            f"Cannot subtract matrices: Matrix A is {rows_a}x{cols_a} but "
            f"Matrix B is {rows_b}x{cols_b}. Both matrices must be the same size."
        )

    result = (np.array(a) - np.array(b)).tolist()

    steps = [
        {
            "title": "Step 1: Check dimensions",
            "explanation": (
                f"Matrix A is {rows_a}\u00d7{cols_a} and Matrix B is "
                f"{rows_b}\u00d7{cols_b}. Since they match, subtraction is possible."
            ),
            "matrix": None,
        },
        {
            "title": "Step 2: Subtract corresponding elements",
            "explanation": (
                "Each element in the result is (element of A) minus "
                "(element of B) at the same position."
            ),
            "matrix": None,
        },
        {"title": "Final Result", "explanation": "A \u2212 B =", "matrix": result},
    ]
    return result, steps


def multiply_matrices(a, b):
    rows_a, cols_a = _dimensions(a)
    rows_b, cols_b = _dimensions(b)

    if cols_a != rows_b:
        raise ValueError(
            f"Cannot multiply matrices: Matrix A is {rows_a}x{cols_a} but "
            f"Matrix B is {rows_b}x{cols_b}. The number of columns in A must "
            f"match the number of rows in B."
        )

    result = (np.array(a) @ np.array(b)).tolist()

    # Show exactly how the first cell of the result is computed, as a
    # concrete worked example of the row-by-column method.
    terms = " + ".join(f"({a[0][k]:g}\u00d7{b[k][0]:g})" for k in range(cols_a))
    example_value = sum(a[0][k] * b[k][0] for k in range(cols_a))

    steps = [
        {
            "title": "Step 1: Check dimensions",
            "explanation": (
                f"Matrix A is {rows_a}\u00d7{cols_a} and Matrix B is "
                f"{rows_b}\u00d7{cols_b}. Since A's columns ({cols_a}) match "
                f"B's rows ({rows_b}), multiplication is possible. The result "
                f"will be {rows_a}\u00d7{cols_b}."
            ),
            "matrix": None,
        },
        {
            "title": "Step 2: Multiply row by column",
            "explanation": (
                "Each element in the result comes from multiplying a row of "
                f"A by a column of B and summing the products. For example, "
                f"element (1,1) = {terms} = {example_value:g}."
            ),
            "matrix": None,
        },
        {
            "title": "Step 3: Repeat for every position",
            "explanation": (
                "The same row-by-column process is repeated for every "
                "element in the result."
            ),
            "matrix": None,
        },
        {"title": "Final Result", "explanation": "A \u00d7 B =", "matrix": result},
    ]
    return result, steps


def scalar_multiply(a, scalar):
    result = (np.array(a) * scalar).tolist()

    steps = [
        {
            "title": "Step 1: Multiply every element by the scalar",
            "explanation": f"Each element of the matrix is multiplied by {scalar:g}.",
            "matrix": None,
        },
        {
            "title": "Final Result",
            "explanation": f"{scalar:g} \u00d7 A =",
            "matrix": result,
        },
    ]
    return result, steps


def transpose_matrix(a):
    result = np.array(a).T.tolist()

    steps = [
        {
            "title": "Step 1: Swap rows and columns",
            "explanation": (
                "Each row of the original matrix becomes a column in the result."
            ),
            "matrix": None,
        },
        {"title": "Final Result", "explanation": "A\u1d40 =", "matrix": result},
    ]
    return result, steps


def trace_matrix(a):
    rows, cols = _dimensions(a)
    if rows != cols:
        raise ValueError(
            f"Trace is only defined for square matrices. Your matrix is "
            f"{rows}x{cols}."
        )

    arr = np.array(a)
    diagonal = [arr[i][i] for i in range(rows)]
    value = float(np.trace(arr))
    diag_str = " + ".join(f"{d:g}" for d in diagonal)

    steps = [
        {
            "title": "Step 1: Identify the diagonal elements",
            "explanation": f"The diagonal elements are: {', '.join(f'{d:g}' for d in diagonal)}.",
            "matrix": None,
        },
        {
            "title": "Step 2: Sum the diagonal",
            "explanation": f"Trace = {diag_str} = {value:g}",
            "matrix": None,
        },
    ]
    return value, steps


def rank_matrix(a):
    arr = np.array(a)
    value = int(np.linalg.matrix_rank(arr))

    steps = [
        {
            "title": "Step 1: Row reduce the matrix",
            "explanation": (
                "The matrix is reduced to row echelon form to count the "
                "number of non-zero (independent) rows."
            ),
            "matrix": None,
        },
        {
            "title": "Step 2: Count independent rows",
            "explanation": f"The number of linearly independent rows is {value}.",
            "matrix": None,
        },
        {"title": "Final Result", "explanation": f"Rank = {value}", "matrix": None},
    ]
    return value, steps


def check_symmetric(a):
    rows, cols = _dimensions(a)
    if rows != cols:
        raise ValueError(
            f"Symmetry is only defined for square matrices. Your matrix is "
            f"{rows}x{cols}."
        )

    arr = np.array(a)
    transpose = arr.T
    is_symmetric = bool(np.array_equal(arr, transpose))

    steps = [
        {
            "title": "Step 1: Compute the transpose",
            "explanation": "Flip the matrix over its diagonal (swap rows and columns).",
            "matrix": transpose.tolist(),
        },
        {
            "title": "Step 2: Compare with the original",
            "explanation": "If every element matches the original matrix, the matrix is symmetric.",
            "matrix": None,
        },
    ]
    return is_symmetric, steps
