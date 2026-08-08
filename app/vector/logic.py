"""
Vector Studio - mathematical logic.
"""

import math
import numpy as np


def parse_vector_text(text, label="Vector"):
    text = text.strip()
    if not text:
        raise ValueError(f"{label} cannot be empty.")

    parts = text.replace(",", " ").split()
    try:
        values = [float(p) for p in parts]
    except ValueError:
        raise ValueError(f"{label} contains something that is not a number.")

    if len(values) < 2:
        raise ValueError(f"{label} needs at least 2 components.")

    return values


def vector_add(a, b):
    if len(a) != len(b):
        raise ValueError(f"Cannot add vectors: Vector A has {len(a)} components but Vector B has {len(b)}. They must match.")
    result = (np.array(a) + np.array(b)).tolist()
    steps = [
        {"title": "Step 1: Check dimensions", "explanation": f"Both vectors have {len(a)} components, so addition is possible.", "matrix": None},
        {"title": "Step 2: Add corresponding components", "explanation": "Add each pair of components: (a1+b1, a2+b2, ...).", "matrix": None},
        {"title": "Final Result", "explanation": f"A + B = {result}", "matrix": None},
    ]
    return result, steps


def vector_subtract(a, b):
    if len(a) != len(b):
        raise ValueError(f"Cannot subtract vectors: Vector A has {len(a)} components but Vector B has {len(b)}. They must match.")
    result = (np.array(a) - np.array(b)).tolist()
    steps = [
        {"title": "Step 1: Check dimensions", "explanation": f"Both vectors have {len(a)} components, so subtraction is possible.", "matrix": None},
        {"title": "Step 2: Subtract corresponding components", "explanation": "Subtract each pair of components: (a1-b1, a2-b2, ...).", "matrix": None},
        {"title": "Final Result", "explanation": f"A \u2212 B = {result}", "matrix": None},
    ]
    return result, steps


def scalar_multiply_vector(a, scalar):
    result = (np.array(a) * scalar).tolist()
    steps = [
        {"title": "Step 1: Multiply every component by the scalar", "explanation": f"Each component is multiplied by {scalar:g}.", "matrix": None},
        {"title": "Final Result", "explanation": f"{scalar:g} \u00d7 A = {result}", "matrix": None},
    ]
    return result, steps


def dot_product(a, b):
    if len(a) != len(b):
        raise ValueError(f"Cannot compute dot product: Vector A has {len(a)} components but Vector B has {len(b)}. They must match.")
    terms = " + ".join(f"({a[i]:g}\u00d7{b[i]:g})" for i in range(len(a)))
    result = float(np.dot(a, b))
    steps = [
        {"title": "Step 1: Multiply corresponding components", "explanation": f"A \u00b7 B = {terms}", "matrix": None},
        {"title": "Step 2: Sum the products", "explanation": f"A \u00b7 B = {result:g}", "matrix": None},
    ]
    return result, steps


def cross_product(a, b):
    if len(a) != 3 or len(b) != 3:
        raise ValueError("Cross product is only defined for 3D vectors (3 components each).")
    result = np.cross(a, b).tolist()
    steps = [
        {"title": "Step 1: Apply the cross product formula", "explanation": "A \u00d7 B = (a2b3 \u2212 a3b2, a3b1 \u2212 a1b3, a1b2 \u2212 a2b1)", "matrix": None},
        {"title": "Final Result", "explanation": f"A \u00d7 B = {result}", "matrix": None},
    ]
    return result, steps


def magnitude(a):
    value = float(np.linalg.norm(a))
    squares = " + ".join(f"{x:g}\u00b2" for x in a)
    steps = [
        {"title": "Step 1: Square each component and sum", "explanation": f"|A| = \u221a({squares})", "matrix": None},
        {"title": "Final Result", "explanation": f"|A| = {value:g}", "matrix": None},
    ]
    return value, steps


def normalize(a):
    mag = float(np.linalg.norm(a))
    if mag == 0:
        raise ValueError("Cannot normalize the zero vector (it has no direction).")
    result = (np.array(a) / mag).tolist()
    steps = [
        {"title": "Step 1: Compute the magnitude", "explanation": f"|A| = {mag:g}", "matrix": None},
        {"title": "Step 2: Divide each component by the magnitude", "explanation": "This produces a vector of length 1 in the same direction.", "matrix": None},
        {"title": "Final Result", "explanation": f"Unit vector = {result}", "matrix": None},
    ]
    return result, steps
