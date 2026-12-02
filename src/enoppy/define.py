"""Declare an engineering problem without writing a constructor."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, TypeVar

import numpy as np

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

    from .engineer import Engineer

    #: A declared box, either a sequence of pairs or an (n, 2) array.
    Bounds = Sequence[tuple[float, float]] | np.ndarray

_T = TypeVar("_T")


def frozen(values: Any) -> np.ndarray:
    """Return a read-only array holding a copy of ``values``.

    A problem constant lives on the class, so every instance and every later
    subclass shares it. Freezing the array makes writing into it raise
    :class:`ValueError` instead of quietly editing the benchmark for everybody,
    which is the runtime half of the ``Final``/``ClassVar`` annotations the
    problems declare. The copy is taken first, so the caller keeps its own.

    Parameters
    ----------
    values : array-like
        Any input :func:`numpy.array` accepts.

    Returns
    -------
    np.ndarray
        An array with ``flags.writeable`` set to ``False``.
    """
    array = np.array(values, copy=True)
    array.flags.writeable = False
    return array


def _copy_bounds(bounds: Bounds) -> Bounds:
    """Freeze a declared box so no two instances can share one mutable object."""
    if isinstance(bounds, np.ndarray):
        return frozen(bounds)
    return tuple((float(pair[0]), float(pair[1])) for pair in bounds)


def define(
    *,
    name: str | None = None,
    bounds: Bounds | Callable[[Any], Bounds] | None = None,
    n_dims: int | Callable[[Any], int] | None = None,
    n_objs: int | Callable[[Any], int] | None = None,
    n_cons: int | Callable[[Any], int] | None = None,
    n_eq_cons: int | Callable[[Any], int] | None = None,
    n_ineq_cons: int | Callable[[Any], int] | None = None,
    f_global: float | None = None,
    x_global: np.ndarray | None = None,
    epsilon: float | None = None,
    w: float | None = None,
    of: type[Engineer] | None = None,
) -> Callable[[_T], _T]:
    """Declare a problem's name, shape and optima as class attributes.

    Each value is written to the private attribute the base reads (``_name``,
    ``_bounds``, ``_n_dims``, ...) and exposed through the matching read-only
    property, so the declaration cannot be edited through an instance. The
    decorated class is otherwise returned unchanged: it stays a normal
    :class:`~enoppy.engineer.Engineer` subclass, ``f_penalty`` remains
    injectable through the inherited constructor, ``isinstance`` and pickling
    behave as usual, and the base class stays visible in the class statement
    where static typing can see it.

    Every argument is optional. A value left out is **not written**, so the class
    inherits it from its parent or from the engine default; decorating with only
    ``name`` and ``f_global`` is the normal form for a problem whose shape comes
    from a shared base.

    Any of ``bounds``, ``n_dims``, ``n_objs``, ``n_cons``, ``n_eq_cons`` and
    ``n_ineq_cons`` may be a callable taking the class. It is resolved per
    instantiation, which is how a base shared by several problems declares a
    shape that depends on its subclasses::

        @define(name="SOPWM inverter", bounds=lambda cls: [(0.0, 90.0)] * cls.DIMS)
        class _SOPWMInverterProblem(Engineer):
            DIMS: ClassVar[int] = 25

    A problem's own constants are UPPER_CASE and declared ``Final`` (or
    ``ClassVar`` when a subclass is meant to replace them), and :func:`frozen`
    keeps an array constant from being edited in place.

    Parameters
    ----------
    name : str, optional
        Human-readable problem name, exposed as ``problem.name``.
    bounds : sequence of tuple, np.ndarray, or callable, optional
        One ``(lower, upper)`` pair per variable. A sequence is copied, so two
        instances never share one mutable box.
    n_dims : int or callable, optional
        Number of decision variables; derived from ``bounds`` when omitted.
    n_objs : int or callable, optional
        Number of objective functions.
    n_cons : int or callable, optional
        Number of constraints returned by :meth:`Engineer.constraints`.
    n_eq_cons : int or callable, optional
        Number of equality constraints.
    n_ineq_cons : int or callable, optional
        Number of inequality constraints.
    f_global : float, optional
        Best-known objective value, when published.
    x_global : np.ndarray, optional
        A known location of the optimum; frozen on the class, copied per instance.
    epsilon : float, optional
        Equality tolerance; ``1e-4``, the CEC2020 rule, when omitted.
    w : float, optional
        Penalty weight of :meth:`Engineer.default_penalty`.
    of : type, optional
        Base the class is required to derive from; raises at decoration if not.

    Examples
    --------
    >>> @define(name="Cantilever beam", bounds=[(0.01, 100.0)] * 5, n_cons=1)
    ... class CantileverBeamProblem(Engineer):
    ...     def objectives(self, x):
    ...         return np.array([0.6224 * np.sum(x)])
    """

    def wrap(cls: Any) -> Any:
        if of is not None and not issubclass(cls, of):
            msg = f"{cls.__name__} must derive from {of.__name__}"
            raise TypeError(msg)
        if name is not None:
            cls._name = name
        if bounds is not None:
            cls._bounds = _copy_bounds(bounds) if not callable(bounds) else bounds
        if n_dims is not None:
            cls._n_dims = n_dims
        if n_objs is not None:
            cls._n_objs = n_objs
        if n_cons is not None:
            cls._n_cons = n_cons
        if n_eq_cons is not None:
            cls._n_eq_cons = n_eq_cons
        if n_ineq_cons is not None:
            cls._n_ineq_cons = n_ineq_cons
        if f_global is not None:
            cls._f_global = f_global
        if x_global is not None:
            cls._x_global = frozen(np.asarray(x_global))
        if epsilon is not None:
            cls._epsilon = epsilon
        if w is not None:
            cls._w = w
        if not callable(bounds) and bounds is not None and not callable(n_dims) and n_dims is not None and n_dims != len(bounds):
            msg = f"bounds has {len(bounds)} entries but n_dims is {n_dims}"
            raise ValueError(msg)
        return cls

    return wrap
