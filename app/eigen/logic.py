"""
Eigen Studio - mathematical logic.

Uses SymPy (not NumPy) here because eigenvalues/eigenvectors are much
easier for a student to follow as exact fractions/symbols rather than
noisy floating point numbers.
"""

from fractions import Fraction
import sympy as sp


def _to_exact(value):
    """Convert a Python float to a clean exact Rational (e.g. 0.5 -> 1/2)."""
    frac = Fraction(value).limit_denominator(10 ** 6)
    return sp.Rational(frac.numerator, frac.denominator)


def eigen_analysis(a):
    rows, cols = len(a), len(a[0])
    if rows != cols:
        raise ValueError(f"Eigenvalues are only defined for square matrices. Your matrix is {rows}x{cols}.")

    exact_a = [[_to_exact(v) for v in row] for row in a]
    matrix = sp.Matrix(exact_a)
    n = rows
    lam = sp.symbols("lambda")

    char_poly = matrix.charpoly(lam)
    char_expr = sp.expand(char_poly.as_expr())

    steps = [
        {"title": "Step 1: Starting matrix", "explanation": f"This is a {n}\u00d7{n} matrix.", "matrix": [[str(v) for v in row] for row in exact_a]},
        {"title": "Step 2: Characteristic polynomial", "explanation": f"det(A \u2212 \u03bbI) = {char_expr} = 0", "matrix": None},
    ]

    eigenvals = matrix.eigenvals()  # {eigenvalue: multiplicity}
    eigen_list = []
    for value, multiplicity in eigenvals.items():
        eigen_list.append({"value": str(value), "multiplicity": multiplicity})

    eigenvals_text = ", ".join(f"\u03bb = {e['value']} (multiplicity {e['multiplicity']})" for e in eigen_list)
    steps.append({"title": "Step 3: Solve for \u03bb", "explanation": f"Solving the characteristic polynomial gives: {eigenvals_text}", "matrix": None})

    eigenvects = matrix.eigenvects()  # [(eigenvalue, multiplicity, [eigenvectors])]
    vector_results = []
    for value, multiplicity, vects in eigenvects:
        vect_strs = [str(v.T.tolist()[0]) for v in vects]
        vector_results.append({"value": str(value), "vectors": vect_strs})
        steps.append({
            "title": f"Step 4: Eigenvector(s) for \u03bb = {value}",
            "explanation": f"Solve (A \u2212 {value}I)v = 0. Eigenvector(s): {', '.join(vect_strs)}",
            "matrix": None,
        })

    is_diagonalizable = matrix.is_diagonalizable()
    diagonalization = None
    if is_diagonalizable:
        p_matrix, d_matrix = matrix.diagonalize()
        diagonalization = {
            "p": [[str(v) for v in row] for row in p_matrix.tolist()],
            "d": [[str(v) for v in row] for row in d_matrix.tolist()],
        }
        steps.append({
            "title": "Step 5: Diagonalization",
            "explanation": "This matrix IS diagonalizable: A = PDP\u207b\u00b9, where P's columns are the eigenvectors and D is diagonal with the eigenvalues.",
            "matrix": None,
        })
    else:
        steps.append({
            "title": "Step 5: Diagonalization",
            "explanation": "This matrix is NOT diagonalizable (it doesn't have enough independent eigenvectors).",
            "matrix": None,
        })

    result = {
        "characteristic_polynomial": str(char_expr),
        "eigenvalues": eigen_list,
        "eigenvectors": vector_results,
        "is_diagonalizable": is_diagonalizable,
        "diagonalization": diagonalization,
    }

    return result, steps
