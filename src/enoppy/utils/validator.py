#!/usr/bin/env python
# Created by "Thieu" at 21:39, 29/06/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Validation helpers for values and types."""

from collections.abc import Sequence
from numbers import Integral, Real
from typing import Any


def is_in_bound(value: float, bound: Sequence[float]) -> bool:
    """
    Check whether ``value`` lies inside an inclusive bound.

    Both ``tuple`` and ``list`` bounds use the same inclusive rule
    ``bound[0] <= value <= bound[1]``. Infinite endpoints are supported, and a
    reversed bound (``bound[0] > bound[1]``) is never satisfied.

    Parameters
    ----------
    value : float
        Value to check.
    bound : Sequence[float]
        Two-element ``(lower, upper)`` bound.

    Returns
    -------
    bool
        ``True`` when ``value`` is within the bound, otherwise ``False``.
    """
    lower, upper = bound[0], bound[1]
    if lower > upper:
        return False
    return bool(lower <= value <= upper)


def is_str_in_list(value: str, my_list: list[Any] | None) -> bool:
    """
    Check whether a string is present in a list.

    Parameters
    ----------
    value : str
        Value to look for.
    my_list : list[Any] or None
        Candidate list. A non-list or ``None`` always yields ``False``.

    Returns
    -------
    bool
        ``True`` when ``value`` is a string contained in ``my_list``.
    """
    if not isinstance(my_list, list):
        return False
    return isinstance(value, str) and value in my_list


def check_int(name: str, value: float, bound: Sequence[float] | None = None) -> int:
    """
    Validate an integer value and return it as ``int``.

    Integers and integral floats (for example ``3.0``) are accepted; booleans
    and non-integral floats are rejected. When ``bound`` is given, the value
    must satisfy the inclusive :func:`is_in_bound` rule.

    Parameters
    ----------
    name : str
        Parameter name used in the error message.
    value : int or float
        Value to validate.
    bound : Sequence[float] or None
        Optional inclusive ``(lower, upper)`` bound.

    Returns
    -------
    int
        The validated value.

    Raises
    ------
    ValueError
        If ``value`` is not an integral number or falls outside ``bound``.
    """
    if isinstance(value, bool) or not isinstance(value, Real) or (not isinstance(value, Integral) and not float(value).is_integer()):
        msg = f"'{name}' must be an integer, got {value!r}."
        raise ValueError(msg)
    result = int(value)
    if bound is not None and not is_in_bound(result, bound):
        msg = f"'{name}' must be an integer within {tuple(bound)}, got {result!r}."
        raise ValueError(msg)
    return result


def check_float(name: str, value: float, bound: Sequence[float] | None = None) -> float:
    """
    Validate a float value and return it as ``float``.

    Integers are accepted and cast to ``float``; booleans are rejected. When
    ``bound`` is given, the value must satisfy the inclusive
    :func:`is_in_bound` rule.

    Parameters
    ----------
    name : str
        Parameter name used in the error message.
    value : int or float
        Value to validate.
    bound : Sequence[float] or None
        Optional inclusive ``(lower, upper)`` bound.

    Returns
    -------
    float
        The validated value.

    Raises
    ------
    ValueError
        If ``value`` is not a number or falls outside ``bound``.
    """
    if isinstance(value, bool) or not isinstance(value, Real):
        msg = f"'{name}' must be a float, got {value!r}."
        raise ValueError(msg)  # noqa: TRY004
    result = float(value)
    if bound is not None and not is_in_bound(result, bound):
        msg = f"'{name}' must be a float within {tuple(bound)}, got {result!r}."
        raise ValueError(msg)
    return result


def check_str(name: str, value: str, bound: Sequence[str] | None = None) -> str:
    """
    Validate a string value.

    Parameters
    ----------
    name : str
        Parameter name used in the error message.
    value : str
        Value to validate.
    bound : Sequence[str] or None
        Optional collection of allowed strings.

    Returns
    -------
    str
        The validated value.

    Raises
    ------
    ValueError
        If ``value`` is not a string or is not contained in ``bound``.
    """
    if not isinstance(value, str) or (bound is not None and value not in bound):
        msg = f"'{name}' must be a string within {bound!r}, got {value!r}."
        raise ValueError(msg)
    return value


def check_bool(name: str, value: bool, bound: Sequence[bool] = (True, False)) -> bool:
    """
    Validate a boolean value.

    Parameters
    ----------
    name : str
        Parameter name used in the error message.
    value : bool
        Value to validate.
    bound : Sequence[bool]
        Collection of allowed booleans, ``(True, False)`` by default.

    Returns
    -------
    bool
        The validated value.

    Raises
    ------
    ValueError
        If ``value`` is not a boolean or is not contained in ``bound``.
    """
    if not isinstance(value, bool) or value not in bound:
        msg = f"'{name}' must be a boolean within {bound!r}, got {value!r}."
        raise ValueError(msg)
    return value


def check_tuple_int(name: str, values: Sequence[int], bounds: Sequence[tuple[float, float]] | None = None) -> tuple[int, ...]:
    """
    Validate a non-empty sequence of integers.

    Parameters
    ----------
    name : str
        Parameter name used in the error message.
    values : Sequence[int]
        At least one integer. Booleans are rejected.
    bounds : Sequence[tuple[float, float]] or None
        Optional per-item inclusive bounds. Its length must match ``values``.

    Returns
    -------
    tuple[int, ...]
        The validated values. A list input is returned as a tuple.

    Raises
    ------
    ValueError
        If ``values`` is empty, contains a non-integer, or does not match
        ``bounds`` in length or range.
    """
    if not isinstance(values, (tuple, list)) or len(values) == 0:
        msg = f"'{name}' must be a non-empty tuple or list, got {values!r}."
        raise ValueError(msg)
    invalid = [item for item in values if isinstance(item, bool) or not isinstance(item, Integral)]
    if invalid:
        msg = f"'{name}' must contain integers, got invalid item(s) {invalid!r}."
        raise ValueError(msg)
    result = tuple(int(item) for item in values)
    if bounds is not None:
        if len(bounds) != len(result):
            msg = f"'{name}' has length {len(result)} but {len(bounds)} bounds were given."
            raise ValueError(msg)
        invalid = [item for item, bound in zip(result, bounds, strict=True) if not is_in_bound(item, bound)]
        if invalid:
            msg = f"'{name}' has item(s) {invalid!r} outside the bounds {tuple(map(tuple, bounds))!r}."
            raise ValueError(msg)
    return result


def check_tuple_float(name: str, values: Sequence[int | float], bounds: Sequence[tuple[float, float]] | None = None) -> tuple[float, ...]:
    """
    Validate a non-empty sequence of real numbers.

    Parameters
    ----------
    name : str
        Parameter name used in the error message.
    values : Sequence[int or float]
        At least one number. Booleans are rejected.
    bounds : Sequence[tuple[float, float]] or None
        Optional per-item inclusive bounds. Its length must match ``values``.

    Returns
    -------
    tuple[float, ...]
        The validated values. A list input is returned as a tuple.

    Raises
    ------
    ValueError
        If ``values`` is empty, contains a non-number, or does not match
        ``bounds`` in length or range.
    """
    if not isinstance(values, (tuple, list)) or len(values) == 0:
        msg = f"'{name}' must be a non-empty tuple or list, got {values!r}."
        raise ValueError(msg)
    invalid = [item for item in values if isinstance(item, bool) or not isinstance(item, Real)]
    if invalid:
        msg = f"'{name}' must contain numbers, got invalid item(s) {invalid!r}."
        raise ValueError(msg)
    result = tuple(float(item) for item in values)
    if bounds is not None:
        if len(bounds) != len(result):
            msg = f"'{name}' has length {len(result)} but {len(bounds)} bounds were given."
            raise ValueError(msg)
        invalid = [item for item, bound in zip(result, bounds, strict=True) if not is_in_bound(item, bound)]
        if invalid:
            msg = f"'{name}' has item(s) {invalid!r} outside the bounds {tuple(map(tuple, bounds))!r}."
            raise ValueError(msg)
    return result
