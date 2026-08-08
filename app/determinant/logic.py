"""
Determinant Studio - mathematical logic.
"""

import numpy as np


def _dimensions(matrix):
    return len(matrix), len(matrix[0])


def _minor(matrix, row, col):
    return [
        [matrix[r][c] for c in range(len(matrix)) if c != col]
        for r in range(len(matrix)) if r != row
    ]


def determinant(a):
    rows, cols = _dimensions(a)
    if rows != cols:
        raise ValueError(f"Determinant is only defined for square matrices. Your matrix is {rows}x{cols}.")

    n = rows
    value = float(np.linalg.det(np.array(a)))
    # Round away tiny floating point noise (e.g. -1.2e-16 instead of 0)
    if abs(value) < 1e-10:
        value = 0.0

    steps = [{
        "title": "Step 1: Starting matrix",
        "explanation": f"This is a {n}\u00d7{n} matrix.",
        "matrix": a,
    }]

    if n == 1:
        steps.append({"title": "Final Result", "explanation": f"det(A) = {a[0][0]:g}", "matrix": None})
        return a[0][0], steps

    if n == 2:
        term1 = a[0][0] * a[1][1]
        term2 = a[0][1] * a[1][0]
        value = term1 - term2
        steps.append({
            "title": "Step 2: Apply the 2\u00d72 formula",
            "explanation": f"det(A) = ({a[0][0]:g}\u00d7{a[1][1]:g}) \u2212 ({a[0][1]:g}\u00d7{a[1][0]:g}) = {term1:g} \u2212 {term2:g} = {value:g}",
            "matrix": None,
        })
        return value, steps

    # For 3x3 and larger: show one level of cofactor expansion along the
    # first row (the minors), then give the final value. Showing every
    # level of recursion for larger matrices would produce an unreasonably
    # long list of steps, so we cap the detailed expansion at one level.
    terms_desc = []
    for col in range(n):
        minor = _minor(a, 0, col)
        minor_det = float(np.linalg.det(np.array(minor)))
        sign = "+" if col % 2 == 0 else "\u2212"
        terms_desc.append(f"{sign} {a[0][col]:g} \u00d7 det(minor {col + 1})")
        steps.append({
            "title": f"Step 2.{col + 1}: Minor for element (1,{col + 1})",
            "explanation": f"Remove row 1 and column {col + 1}. This minor's determinant is {minor_det:g}.",
            "matrix": minor,
        })

    steps.append({
        "title": "Step 3: Combine the cofactor terms",
        "explanation": "det(A) = " + " ".join(terms_desc),
        "matrix": None,
    })
    steps.append({"title": "Final Result", "explanation": f"det(A) = {value:g}", "matrix": None})

    return value, steps


def cramers_rule(a, b):
    rows, cols = _dimensions(a)
    if rows != cols:
        raise ValueError(f"Cramer's Rule requires a square coefficient matrix. Yours is {rows}x{cols}.")
    if len(b) != rows:
        raise ValueError(f"The right-hand-side vector must have {rows} value(s) to match the matrix, but it has {len(b)}.")

    arr_a = np.array(a)
    det_a = float(np.linalg.det(arr_a))
    if abs(det_a) < 1e-10:
        raise ValueError("det(A) = 0, so Cramer's Rule cannot be used (the system has no unique solution).")

    n = rows
    steps = [
        {"title": "Step 1: Coefficient matrix A", "explanation": f"det(A) = {det_a:g} (must be non-zero for Cramer's Rule to apply).", "matrix": a},
    ]

    solution = []
    for i in range(n):
        a_i = [row[:] for row in a]
        for r in range(n):
            a_i[r][i] = b[r]
        det_i = float(np.linalg.det(np.array(a_i)))
        x_i = det_i / det_a
        solution.append(x_i)
        steps.append({
            "title": f"Step {i + 2}: Replace column {i + 1} with b",
            "explanation": f"det(A{i + 1}) = {det_i:g}, so x{i + 1} = det(A{i + 1}) / det(A) = {det_i:g} / {det_a:g} = {x_i:g}",
            "matrix": a_i,
        })

    sol_text = ", ".join(f"x{i + 1} = {solution[i]:g}" for i in range(n))
    steps.append({"title": "Final Result", "explanation": sol_text, "matrix": None})

    return solution, steps
