"""Read-only array constants for problem declarations."""

from __future__ import annotations

from typing import Any

import numpy as np


class _StaticMeta(type):
    """Return a frozen array when :class:`Static` is subscripted."""

    def __getitem__(cls, values: Any) -> np.ndarray:
        """Return a read-only copy of ``values``."""
        array = np.array(values, copy=True)
        array.flags.writeable = False
        return array


class Static(metaclass=_StaticMeta):
    """Declare a read-only array constant as ``Static[[...]]``.

    A problem constant lives on the class, so every instance and every later
    subclass shares it. Assigning the result of ``Static[...]`` makes writing
    into the array raise :class:`ValueError` instead of quietly editing the
    benchmark for everybody, which is the runtime half of the
    ``Final``/``ClassVar`` annotations the problems declare. The array is
    copied first, so the caller keeps its own input.

    The value is given as the subscription, not as a call::

        Q: Final[np.ndarray] = Static[[40000, 20000]]
        S: Final[np.ndarray] = Static[[[2, 3, 4], [4, 6, 3]]]

    Annotate the destination (``Final[np.ndarray]``, ``ClassVar[np.ndarray]`` or
    a plain ``np.ndarray`` for a local): mypy reads an unannotated
    ``name = Static[...]`` assignment as a type alias, not as a value.

    Any expression NumPy can turn into an array is accepted, including a value
    computed at import time::

        ORDERS: Final[np.ndarray] = Static[np.arange(1.0, 10.0)]

    Examples
    --------
    >>> Q = Static[[40000, 20000]]
    >>> Q.flags.writeable
    False

    Raises
    ------
    ValueError
        When the returned array is written to.
    """

    __slots__ = ()
