"""
Transformation Studio - mathematical logic.
"""

import numpy as np


def apply_transformation(matrix, vector):
    rows, cols = len(matrix), len(matrix[0])
    if cols != len(vector):
        raise ValueError(f"Cannot apply this transformation: the matrix has {cols} columns but the vector has {len(vector)} components. They must match.")

    result = (np.array(matrix) @ np.array(vector)).tolist()

    terms = []
    for r in range(rows):
        row_terms = " + ".join(f"({matrix[r][k]:g}\u00d7{vector[k]:g})" for k in range(cols))
        terms.append(f"row {r + 1}: {row_terms} = {result[r]:g}")

    steps = [
        {"title": "Step 1: Set up the multiplication", "explanation": "The transformed vector is T(v) = A \u00d7 v.", "matrix": None},
        {"title": "Step 2: Multiply each row of A by v", "explanation": " | ".join(terms), "matrix": None},
        {"title": "Final Result", "explanation": f"T(v) = {result}", "matrix": None},
    ]
    return result, steps


def change_of_basis(basis_vectors, vector):
    """
    basis_vectors: list of basis vectors (each a list of numbers) forming
    the columns of the basis matrix P.
    vector: the vector's coordinates in the STANDARD basis.
    Returns the vector's coordinates in the new basis: c = P^-1 * v.
    """
    n = len(vector)
    if any(len(b) != n for b in basis_vectors):
        raise ValueError(f"Every basis vector must have {n} components to match the input vector.")
    if len(basis_vectors) != n:
        raise ValueError(f"You need exactly {n} basis vectors to form a basis for {n}-dimensional space.")

    p_matrix = np.array(basis_vectors).T  # basis vectors as columns
    det_p = np.linalg.det(p_matrix)
    if abs(det_p) < 1e-10:
        raise ValueError("These vectors are linearly dependent and do not form a valid basis.")

    p_inv = np.linalg.inv(p_matrix)
    coords = (p_inv @ np.array(vector)).tolist()

    steps = [
        {"title": "Step 1: Build the basis matrix P", "explanation": "Each basis vector becomes a column of P.", "matrix": p_matrix.tolist()},
        {"title": "Step 2: Compute P\u207b\u00b9", "explanation": f"det(P) = {det_p:g}, so P is invertible.", "matrix": p_inv.tolist()},
        {"title": "Step 3: Multiply P\u207b\u00b9 by the vector", "explanation": "New coordinates = P\u207b\u00b9 \u00d7 v (in the standard basis).", "matrix": None},
        {"title": "Final Result", "explanation": f"Coordinates in the new basis: {coords}", "matrix": None},
    ]
    return coords, steps
