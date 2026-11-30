#!/usr/bin/env python
# Created by "Thieu" at 21:39, 29/06/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Validation helpers for values and types."""

import operator
from typing import Any

import numpy as np


def is_in_bound(value: float, bound: list[float] | tuple[float, float]) -> bool:
    """Check whether ``value`` lies within the given ``bound``."""
    ops = operator.lt
    if type(bound) is list:
        ops = operator.le
    if (bound[0] == float("-inf") and bound[1] == float("inf")) or (bound[0] == float("-inf") and ops(value, bound[1])):
        return True
    return bool((ops(bound[0], value) and bound[1] == float("inf")) or (ops(bound[0], value) and ops(value, bound[1])))


def is_str_in_list(value: str, my_list: list[Any]) -> bool:
    """Check whether the string ``value`` is present in ``my_list``."""
    if type(value) == str and my_list is not None:
        return value in my_list
    return False


def check_int(name: str, value: int, bound: tuple[float, float] | None = None) -> int:
    """Validate and cast ``value`` to an integer, raising on failure."""
    if type(value) in [int, float] and (bound is None or is_in_bound(value, bound)):
        return int(value)
    msg = f"'{name}' is an integer {bound}."
    raise ValueError(msg)


def check_float(name: str, value: int, bound: tuple[float, float] | None = None) -> float:
    """Validate and cast ``value`` to a float, raising on failure."""
    if type(value) in [int, float] and (bound is None or is_in_bound(value, bound)):
        return float(value)
    msg = f"'{name}' is a float {bound}."
    raise ValueError(msg)


def check_str(name: str, value: str, bound: list[str] | None = None) -> str:
    """Validate that ``value`` is a string, raising on failure."""
    if type(value) is str and (bound is None or is_str_in_list(value, bound)):
        return value
    msg = f"'{name}' is a string {bound}."
    raise ValueError(msg)


def check_bool(name: str, value: bool, bound: tuple[bool, ...] = (True, False)) -> bool:
    """Validate that ``value`` is a boolean, raising on failure."""
    if type(value) is bool and value in bound:
        return value
    msg = f"'{name}' is a boolean {bound}."
    raise ValueError(msg)


def check_tuple_int(name: str, values: tuple[int, ...], bounds: list[tuple[float, float]] | None = None) -> tuple[int, ...]:
    """Validate that ``values`` is a tuple of integers, raising on failure."""
    if type(values) in [tuple, list] and len(values) > 1:
        value_flag = [type(item) == int for item in values]
        if np.all(value_flag):
            if bounds is not None and len(bounds) == len(values):
                value_flag = [is_in_bound(item, bound) for item, bound in zip(values, bounds, strict=True)]
                if np.all(value_flag):
                    return values
            else:
                return values
    msg = f"'{name}' are integer {bounds}."
    raise ValueError(msg)


def check_tuple_float(name: str, values: tuple[float, ...], bounds: list[tuple[float, float]] | None = None) -> tuple[float, ...]:
    """Validate that ``values`` is a tuple of floats, raising on failure."""
    if type(values) in [tuple, list] and len(values) > 1:
        value_flag = [type(item) in [int, float] for item in values]
        if np.all(value_flag):
            if bounds is not None and len(bounds) == len(values):
                value_flag = [is_in_bound(item, bound) for item, bound in zip(values, bounds, strict=True)]
                if np.all(value_flag):
                    return values
            else:
                return values
    msg = f"'{name}' are float {bounds}."
    raise ValueError(msg)
