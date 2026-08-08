"""
Equation Studio - mathematical logic.

Solves systems of linear equations from an augmented matrix [A|b] using
exact fraction arithmetic (via Python's Fraction, wrapped in sympy.Rational)
so steps show clean fractions instead of messy decimals.
"""

from fractions import Fraction
import sympy as sp


def parse_augmented_matrix_text(text, label="System"):
    """
    Parses text like:
        2, 1, -1, 8
        -3, -1, 2, -11
        -2, 1, 2, -3
    into a list of lists of sympy Rationals. The last column is the
    right-hand side (b) of each equation.
    """
    text = text.strip()
    if not text:
        raise ValueError(f"{label} cannot be empty.")

    rows = [r.strip() for r in text.split("\n") if r.strip() != ""]
    matrix = []
    expected_cols = None

    for i, row in enumerate(rows):
        parts = row.replace(",", " ").split()

        if expected_cols is None:
            expected_cols = len(parts)
        elif len(parts) != expected_cols:
            raise ValueError(
                f"{label}: row {i + 1} has {len(parts)} value(s), but row 1 "
                f"has {expected_cols}. Every row must have the same number of columns."
            )

        values = []
        for p in parts:
            try:
                frac = Fraction(p)
            except (ValueError, ZeroDivisionError):
                raise ValueError(
                    f"{label}: row {i + 1} contains something that is not a valid number."
                )
            values.append(sp.Rational(frac.numerator, frac.denominator))
        matrix.append(values)

    if expected_cols < 2:
        raise ValueError(
            f"{label}: each row needs at least one coefficient and one "
            f"right-hand-side value."
        )

    return matrix


def _snapshot(matrix):
    return [[str(v) for v in row] for row in matrix]


def _is_inconsistent(m, n_vars):
    return any(all(v == 0 for v in row[:n_vars]) and row[-1] != 0 for row in m)


def gaussian_elimination(matrix):
    """
    Forward elimination to row echelon form, then back substitution.
    Returns (solution, steps, status) where status is one of:
    'unique', 'no_solution', 'infinite'.
    """
    m = [row[:] for row in matrix]
    rows = len(m)
    cols = len(m[0])
    n_vars = cols - 1
    steps = [{
        "title": "Step 1: Starting augmented matrix",
        "explanation": "This represents the system of equations in matrix form [A | b].",
        "matrix": _snapshot(m),
    }]

    pivot_row = 0
    for col in range(n_vars):
        pivot = next((r for r in range(pivot_row, rows) if m[r][col] != 0), None)
        if pivot is None:
            continue

        if pivot != pivot_row:
            m[pivot_row], m[pivot] = m[pivot], m[pivot_row]
            steps.append({
                "title": "Swap rows",
                "explanation": f"Swap row {pivot_row + 1} and row {pivot + 1} to get a non-zero pivot.",
                "matrix": _snapshot(m),
            })

        pivot_val = m[pivot_row][col]
        if pivot_val != 1:
            m[pivot_row] = [v / pivot_val for v in m[pivot_row]]
            steps.append({
                "title": f"Normalize row {pivot_row + 1}",
                "explanation": f"Divide row {pivot_row + 1} by {pivot_val} so the pivot becomes 1.",
                "matrix": _snapshot(m),
            })

        for r in range(pivot_row + 1, rows):
            factor = m[r][col]
            if factor != 0:
                m[r] = [m[r][k] - factor * m[pivot_row][k] for k in range(cols)]
                steps.append({
                    "title": f"Eliminate below pivot (row {r + 1})",
                    "explanation": f"Row {r + 1} = Row {r + 1} \u2212 ({factor}) \u00d7 Row {pivot_row + 1}.",
                    "matrix": _snapshot(m),
                })

        pivot_row += 1
        if pivot_row == rows:
            break

    steps.append({
        "title": "Row echelon form reached",
        "explanation": "The matrix is now in row echelon form.",
        "matrix": _snapshot(m),
    })

    if _is_inconsistent(m, n_vars):
        steps.append({
            "title": "Conclusion",
            "explanation": "A row reduces to 0 = (non-zero), which is impossible. The system has NO solution.",
            "matrix": None,
        })
        return None, steps, "no_solution"

    rank = sum(1 for row in m if any(v != 0 for v in row[:n_vars]))
    if rank < n_vars:
        steps.append({
            "title": "Conclusion",
            "explanation": f"There are only {rank} independent equation(s) for {n_vars} unknown(s). The system has INFINITELY MANY solutions.",
            "matrix": None,
        })
        return None, steps, "infinite"

    solution = [None] * n_vars
    for i in range(n_vars - 1, -1, -1):
        val = m[i][-1]
        for j in range(i + 1, n_vars):
            val -= m[i][j] * solution[j]
        solution[i] = val / m[i][i]

    steps.append({
        "title": "Back substitution",
        "explanation": "Starting from the last row, solve each variable and substitute it into the rows above.",
        "matrix": None,
    })
    sol_text = ", ".join(f"x{i + 1} = {solution[i]}" for i in range(n_vars))
    steps.append({"title": "Final Result", "explanation": sol_text, "matrix": None})

    return [str(v) for v in solution], steps, "unique"


def gauss_jordan(matrix):
    """
    Full row reduction (RREF) - eliminates above AND below each pivot,
    so the solution can be read directly from the last column.
    """
    m = [row[:] for row in matrix]
    rows = len(m)
    cols = len(m[0])
    n_vars = cols - 1
    steps = [{
        "title": "Step 1: Starting augmented matrix",
        "explanation": "This represents the system of equations in matrix form [A | b].",
        "matrix": _snapshot(m),
    }]

    pivot_row = 0
    pivot_cols = []
    for col in range(n_vars):
        pivot = next((r for r in range(pivot_row, rows) if m[r][col] != 0), None)
        if pivot is None:
            continue

        if pivot != pivot_row:
            m[pivot_row], m[pivot] = m[pivot], m[pivot_row]
            steps.append({
                "title": "Swap rows",
                "explanation": f"Swap row {pivot_row + 1} and row {pivot + 1} to get a non-zero pivot.",
                "matrix": _snapshot(m),
            })

        pivot_val = m[pivot_row][col]
        if pivot_val != 1:
            m[pivot_row] = [v / pivot_val for v in m[pivot_row]]
            steps.append({
                "title": f"Normalize row {pivot_row + 1}",
                "explanation": f"Divide row {pivot_row + 1} by {pivot_val}.",
                "matrix": _snapshot(m),
            })

        for r in range(rows):
            if r != pivot_row:
                factor = m[r][col]
                if factor != 0:
                    m[r] = [m[r][k] - factor * m[pivot_row][k] for k in range(cols)]
                    steps.append({
                        "title": f"Eliminate in row {r + 1}",
                        "explanation": f"Row {r + 1} = Row {r + 1} \u2212 ({factor}) \u00d7 Row {pivot_row + 1}, to clear column {col + 1}.",
                        "matrix": _snapshot(m),
                    })

        pivot_cols.append(col)
        pivot_row += 1
        if pivot_row == rows:
            break

    steps.append({
        "title": "Reduced row echelon form reached",
        "explanation": "Every pivot column now has a single 1 and zeros everywhere else.",
        "matrix": _snapshot(m),
    })

    if _is_inconsistent(m, n_vars):
        steps.append({
            "title": "Conclusion",
            "explanation": "A row reduces to 0 = (non-zero), which is impossible. The system has NO solution.",
            "matrix": None,
        })
        return None, steps, "no_solution"

    rank = len(pivot_cols)
    if rank < n_vars:
        steps.append({
            "title": "Conclusion",
            "explanation": f"There are only {rank} independent equation(s) for {n_vars} unknown(s). The system has INFINITELY MANY solutions.",
            "matrix": None,
        })
        return None, steps, "infinite"

    solution = [m[i][-1] for i in range(n_vars)]
    sol_text = ", ".join(f"x{i + 1} = {solution[i]}" for i in range(n_vars))
    steps.append({"title": "Final Result", "explanation": sol_text, "matrix": None})

    return [str(v) for v in solution], steps, "unique"
