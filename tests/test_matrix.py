"""
Tests for app/matrix/logic.py.

Run with:  python -m pytest tests/test_matrix.py -v
"""

import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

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


def test_parse_matrix_text_comma_separated():
    assert parse_matrix_text("1, 2\n3, 4") == [[1.0, 2.0], [3.0, 4.0]]


def test_parse_matrix_text_space_separated():
    assert parse_matrix_text("1 2\n3 4") == [[1.0, 2.0], [3.0, 4.0]]


def test_parse_matrix_text_empty_raises():
    with pytest.raises(ValueError):
        parse_matrix_text("   ")


def test_parse_matrix_text_uneven_rows_raises():
    with pytest.raises(ValueError):
        parse_matrix_text("1, 2\n3, 4, 5")


def test_parse_matrix_text_non_numeric_raises():
    with pytest.raises(ValueError):
        parse_matrix_text("1, abc\n3, 4")


def test_add_matrices():
    result, steps = add_matrices([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    assert result == [[6, 8], [10, 12]]
    assert len(steps) == 3


def test_add_matrices_mismatched_size_raises():
    with pytest.raises(ValueError):
        add_matrices([[1, 2]], [[1, 2], [3, 4]])


def test_subtract_matrices():
    result, _ = subtract_matrices([[5, 6], [7, 8]], [[1, 2], [3, 4]])
    assert result == [[4, 4], [4, 4]]


def test_multiply_matrices():
    result, _ = multiply_matrices([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    assert result == [[19, 22], [43, 50]]


def test_multiply_matrices_incompatible_raises():
    with pytest.raises(ValueError):
        multiply_matrices([[1, 2, 3]], [[1, 2]])


def test_scalar_multiply():
    result, _ = scalar_multiply([[1, 2], [3, 4]], 2)
    assert result == [[2, 4], [6, 8]]


def test_transpose_matrix():
    result, _ = transpose_matrix([[1, 2, 3], [4, 5, 6]])
    assert result == [[1, 4], [2, 5], [3, 6]]


def test_trace_matrix():
    value, _ = trace_matrix([[1, 2], [3, 4]])
    assert value == 5.0


def test_trace_matrix_non_square_raises():
    with pytest.raises(ValueError):
        trace_matrix([[1, 2, 3], [4, 5, 6]])


def test_rank_matrix_full_rank():
    value, _ = rank_matrix([[1, 0], [0, 1]])
    assert value == 2


def test_rank_matrix_deficient():
    value, _ = rank_matrix([[1, 2], [2, 4]])
    assert value == 1


def test_check_symmetric_true():
    is_symmetric, _ = check_symmetric([[1, 2], [2, 1]])
    assert is_symmetric is True


def test_check_symmetric_false():
    is_symmetric, _ = check_symmetric([[1, 2], [3, 1]])
    assert is_symmetric is False


def test_check_symmetric_non_square_raises():
    with pytest.raises(ValueError):
        check_symmetric([[1, 2, 3], [4, 5, 6]])
