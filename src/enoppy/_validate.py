"""Validate the shape and optima a problem declares through :func:`enoppy.functions.define`.

The checks are deliberately cheap: they inspect the declared values only, never
build an instance, never call an objective or a constraint, and never read a
file. A bad value raises :class:`ValueError`; a value of the wrong type raises
:class:`TypeError`. Every message starts with ``label``, the qualified name of
the class being decorated, so a traceback points at the problem that declared it.
"""

from __future__ import annotations

from collections.abc import Sequence
from numbers import Integral, Real
from typing import Any

import numpy as np


def _is_int(value: object) -> bool:
    """Return whether ``value`` is an integer rather than a ``bool``."""
    return isinstance(value, Integral) and not isinstance(value, bool)


def _is_real(value: object) -> bool:
    """Return whether ``value`` is a real number rather than a ``bool``."""
    return isinstance(value, Real) and not isinstance(value, bool)


def _integer(label: str, field: str, value: Any) -> int:
    """Return ``value`` as an integer, rejecting floats and booleans."""
    if not _is_int(value):
        msg = f"{label}: {field} must be an integer, got {value!r}"
        raise TypeError(msg)
    return int(value)


def check_name(label: str, name: object) -> None:
    """Check that a declared problem name is a non-empty string.

    Parameters
    ----------
    label : str
        Qualified class name used to prefix every message.
    name : object
        Declared name, or ``None`` when the class leaves it inherited.

    Raises
    ------
    TypeError
        If ``name`` is neither ``None`` nor a string.
    ValueError
        If ``name`` is an empty string.
    """
    if name is None:
        return
    if not isinstance(name, str):
        msg = f"{label}: name must be a string, got {type(name).__name__}"
        raise TypeError(msg)
    if not name:
        msg = f"{label}: name must not be empty"
        raise ValueError(msg)


def check_counts(
    label: str,
    n_dims: object,
    n_objs: object,
    n_cons: object,
    n_eq_cons: object,
    n_ineq_cons: object,
) -> None:
    """Check the declared dimensions and constraint counts.

    ``None`` fields are skipped, because an omitted argument is inherited from a
    parent or from the engine default. When all three constraint counts are
    concrete and non-negative, ``n_cons`` must be their sum.

    Parameters
    ----------
    label : str
        Qualified class name used to prefix every message.
    n_dims : object
        Number of decision variables; at least one when given.
    n_objs : object
        Number of objectives; at least one when given.
    n_cons : object
        Number of constraints returned by the problem; non-negative when given.
    n_eq_cons : object
        Number of equality constraints; at least ``-1`` when given.
    n_ineq_cons : object
        Number of inequality constraints; at least ``-1`` when given.

    Raises
    ------
    TypeError
        If a concrete count is not an integer or is a boolean.
    ValueError
        If a count is below its minimum or the totals disagree.
    """
    checked: dict[str, int | None] = {}
    fields = (
        ("n_dims", n_dims, 1),
        ("n_objs", n_objs, 1),
        ("n_cons", n_cons, 0),
        ("n_eq_cons", n_eq_cons, -1),
        ("n_ineq_cons", n_ineq_cons, -1),
    )
    for field, value, minimum in fields:
        if value is None:
            checked[field] = None
            continue
        number = _integer(label, field, value)
        if number < minimum:
            msg = f"{label}: {field} must be >= {minimum}, got {number}"
            raise ValueError(msg)
        checked[field] = number

    total = checked["n_cons"]
    equalities = checked["n_eq_cons"]
    inequalities = checked["n_ineq_cons"]
    if total is not None and equalities is not None and inequalities is not None and total >= 0 and equalities >= 0 and inequalities >= 0 and total != equalities + inequalities:
        msg = f"{label}: n_cons ({total}) must equal n_eq_cons + n_ineq_cons ({equalities} + {inequalities})"
        raise ValueError(msg)


def _bounds_array(label: str, bounds: object) -> np.ndarray:
    """Return ``bounds`` as a finite ``(n, 2)`` float array, checking its shape."""
    if isinstance(bounds, np.ndarray) or (isinstance(bounds, Sequence) and not isinstance(bounds, (str, bytes))):
        raw = bounds
    else:
        msg = f"{label}: bounds must be an array or a sequence of (lower, upper) pairs, got {type(bounds).__name__}"
        raise TypeError(msg)
    try:
        array = np.asarray(raw, dtype=float)
    except (TypeError, ValueError) as exc:
        msg = f"{label}: bounds must contain numeric (lower, upper) pairs"
        raise ValueError(msg) from exc
    if array.ndim != 2 or array.shape[1] != 2:
        msg = f"{label}: bounds must be a 2-D (n, 2) array, got shape {array.shape}"
        raise ValueError(msg)
    if array.shape[0] == 0:
        msg = f"{label}: bounds must contain at least one pair"
        raise ValueError(msg)
    if not np.all(np.isfinite(array)):
        msg = f"{label}: bounds must be finite"
        raise ValueError(msg)
    if np.any(array[:, 0] > array[:, 1]):
        msg = f"{label}: every lower bound must be <= its upper bound"
        raise ValueError(msg)
    return array


def check_bounds(label: str, bounds: object, n_dims: object) -> None:
    """Check a declared box: one finite ``(lower, upper)`` pair per variable.

    Parameters
    ----------
    label : str
        Qualified class name used to prefix every message.
    bounds : object
        Declared box, as a sequence of pairs or an ``(n, 2)`` array, or ``None``.
    n_dims : object
        Declared dimension count, used to check the number of pairs when not
        ``None``.

    Raises
    ------
    TypeError
        If ``bounds`` is not a sequence or array.
    ValueError
        If the box has the wrong shape, a non-finite value, a lower bound above
        its upper bound, or a length that disagrees with ``n_dims``.
    """
    if bounds is None:
        return
    array = _bounds_array(label, bounds)
    if n_dims is None:
        return
    size = _integer(label, "n_dims", n_dims)
    if array.shape[0] != size:
        msg = f"{label}: bounds has {array.shape[0]} entries but n_dims is {size}"
        raise ValueError(msg)


def check_optima(label: str, f_global: object, x_global: object, bounds: object, n_dims: object) -> None:
    """Check the published optimum value and location, when declared.

    Parameters
    ----------
    label : str
        Qualified class name used to prefix every message.
    f_global : object
        Best-known objective value, or ``None`` when unpublished.
    x_global : object
        Known location of the optimum, or ``None`` when unknown.
    bounds : object
        Declared box, used to check that ``x_global`` lies inside it.
    n_dims : object
        Declared dimension count, used to check the length of ``x_global``.

    Raises
    ------
    TypeError
        If ``f_global`` is not a real number or a count is not an integer.
    ValueError
        If ``f_global`` is not finite, or ``x_global`` is not a numeric 1-D vector,
        has the wrong length, or lies outside the declared box.
    """
    if f_global is not None:
        if not _is_real(f_global):
            msg = f"{label}: f_global must be a real number, got {type(f_global).__name__}"
            raise TypeError(msg)
        if not np.isfinite(float(f_global)):  # type: ignore[arg-type]  # narrowed by _is_real
            msg = f"{label}: f_global must be finite, got {f_global!r}"
            raise ValueError(msg)
    if x_global is None:
        return
    try:
        point = np.asarray(x_global, dtype=float)
    except (TypeError, ValueError) as exc:
        msg = f"{label}: x_global must be a numeric vector"
        raise ValueError(msg) from exc
    if point.ndim != 1:
        msg = f"{label}: x_global must be 1-D, got shape {point.shape}"
        raise ValueError(msg)
    if not np.all(np.isfinite(point)):
        msg = f"{label}: x_global must be finite"
        raise ValueError(msg)
    if n_dims is not None:
        size = _integer(label, "n_dims", n_dims)
        if point.shape[0] != size:
            msg = f"{label}: x_global has {point.shape[0]} entries but n_dims is {size}"
            raise ValueError(msg)
    if bounds is None:
        return
    try:
        box = _bounds_array(label, bounds)
    except (TypeError, ValueError):
        # An invalid box is reported by check_bounds; the location check is skipped here.
        return
    if box.shape[0] != point.shape[0]:
        msg = f"{label}: x_global has {point.shape[0]} entries but bounds has {box.shape[0]}"
        raise ValueError(msg)
    if np.any(point < box[:, 0]) or np.any(point > box[:, 1]):
        msg = f"{label}: x_global must lie inside the declared bounds"
        raise ValueError(msg)
