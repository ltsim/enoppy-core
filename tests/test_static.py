"""Tests for the ``Static`` array constant."""

from __future__ import annotations

import numpy as np
import pytest

from enoppy.functions import Static


def test_static_copies_and_locks_its_input() -> None:
    """``Static[...]`` detaches the array from its source and refuses later writes."""
    source = np.array([1.0, 2.0])
    static_array: np.ndarray = Static[source]
    source[0] = 5.0
    assert static_array.tolist() == [1.0, 2.0]
    with pytest.raises(ValueError, match="read-only"):
        static_array[0] = 3.0


def test_static_accepts_nested_literals() -> None:
    """A nested list becomes a read-only matrix."""
    matrix: np.ndarray = Static[[[2, 3, 4], [4, 6, 3]]]
    assert isinstance(matrix, np.ndarray)
    assert matrix.shape == (2, 3)
    assert not matrix.flags.writeable


def test_static_preserves_the_requested_dtype() -> None:
    """The element type comes from the expression, as with ``np.array``."""
    floats: np.ndarray = Static[np.array([1, 2], dtype=float)]
    assert floats.dtype == float
