"""Declare an engineering problem without writing a constructor."""

from __future__ import annotations

from collections.abc import Sequence, Sized
from typing import TYPE_CHECKING, Any, TypeVar

import numpy as np

from ._validate import check_bounds, check_counts, check_name, check_optima
from .engineer import EngineerBase, EngineerProblem

if TYPE_CHECKING:
    from collections.abc import Callable

    #: A declared box, either a sequence of pairs or an (n, 2) array.
    Bounds = Sequence[tuple[float, float]] | np.ndarray

_T = TypeVar("_T")

#: Marker for a callable shape that could not be resolved during validation.
_UNRESOLVED = object()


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


def _require_class(value: Any) -> Any:
    """Return ``value`` after checking that it is a class."""
    if not isinstance(value, type):
        msg = f"@define needs a class, got {type(value).__name__}"
        raise TypeError(msg)
    return value


def _label(cls: type[Any]) -> str:
    """Return the qualified class name used to prefix validation messages."""
    return f"{cls.__module__}.{cls.__qualname__}"


def _normalise_mixins(value: type[Any] | Sequence[type[Any]] | None, cls: type[Any]) -> tuple[type[Any], ...]:
    """Return the declared mixins as a duplicate-free tuple of classes."""
    if value is None:
        return ()
    if isinstance(value, type):
        candidates: Sequence[Any] = (value,)
    elif isinstance(value, Sequence) and not isinstance(value, (str, bytes)):
        candidates = value
    else:
        msg = f"{cls.__name__}: mixins must be a class or a sequence of classes, got {type(value).__name__}"
        raise TypeError(msg)
    normalised: list[type[Any]] = []
    for candidate in candidates:
        if not isinstance(candidate, type):
            msg = f"{cls.__name__}: mixin {candidate!r} is not a class"
            raise TypeError(msg)
        if candidate is cls:
            msg = f"{cls.__name__}: a class cannot be its own mixin"
            raise TypeError(msg)
        if not issubclass(candidate, EngineerBase):
            msg = f"{cls.__name__}: mixin {candidate.__name__} must derive from EngineerProblem"
            raise TypeError(msg)
        if candidate not in normalised:
            normalised.append(candidate)
    return tuple(normalised)


def _effective(cls: type[Any], key: str, mixins: tuple[type[Any], ...], declared: object) -> object:
    """Resolve one shape value from the argument, the class or the first mixin."""
    if declared is not None:
        return declared
    value = getattr(cls, key, None)
    if value is not None:
        return value
    for mixin in mixins:
        value = getattr(mixin, key, None)
        if value is not None:
            return value
    return None


def _resolve(value: object, cls: type[Any]) -> object:
    """Call a callable shape with the decorated class, deferring a failed call."""
    if not callable(value):
        return value
    try:
        return value(cls)
    except Exception:  # a shape that cannot resolve yet is checked at instantiation
        return _UNRESOLVED


def _implements_objectives(cls: type[Any], mixins: tuple[type[Any], ...]) -> bool:
    """Return whether the class or one of its mixins supplies a real objective."""
    inherited = (EngineerBase.objectives, EngineerProblem.objectives)
    return any((method := getattr(owner, "objectives", None)) is not None and method not in inherited for owner in (cls, *mixins))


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
    mixins: type[Any] | Sequence[type[Any]] | None = None,
    strict: bool = True,
) -> Callable[[type[_T]], type[_T]]:
    """Declare a problem's name, shape and optima as class attributes.

    Each value is written to the private attribute the base reads (``_name``,
    ``_bounds``, ``_n_dims``, ...) and exposed through the matching read-only
    property, so the declaration cannot be edited through an instance.

    A problem derives from :class:`~enoppy.engineer.EngineerProblem`, the concrete
    base that supplies the engine::

        @define(name="Cantilever beam", bounds=[(0.01, 100.0)] * 5, n_cons=1)
        class CantileverBeamProblem(EngineerProblem):
            ...

    A shared private base is attached through ``mixins=`` instead of being named
    as a direct base::

        @define(mixins=(_IEEEThirtyBusProblem,), name="...", f_global=...)
        class OptimalPowerFlowFuelCostProblem(EngineerProblem):
            ...

    The decorator returns the decorated class unchanged when it declares no
    mixins. With mixins it returns a class with bases ``(decorated class,
    *mixins)``; :class:`~enoppy.engineer.EngineerBase` is appended when the
    decorated class spells out no engine base. The returned class keeps the
    decorated class's name, module, qualified name and docstring, so pickling and
    ``isinstance`` behave as usual.

    Every argument is optional. A value left out is **not written**, so the class
    inherits it from its parent, a mixin or the engine default; decorating with
    only ``name`` and ``f_global`` is the normal form for a problem whose shape
    comes from a shared base.

    Any of ``bounds``, ``n_dims``, ``n_objs``, ``n_cons``, ``n_eq_cons`` and
    ``n_ineq_cons`` may be a callable taking the class. It is resolved per
    instantiation, which is how a base shared by several problems declares a
    shape that depends on its subclasses::

        @define(name="SOPWM inverter", bounds=lambda cls: [(0.0, 90.0)] * cls.DIMS)
        class _SOPWMInverterProblem(EngineerProblem):
            DIMS: ClassVar[int] = 25

    With ``strict`` enabled, a callable is also called once with the decorated
    class while the class is being declared, and the result is validated. A
    callable that cannot resolve yet (for example because it reads a constant a
    later subclass supplies) is not an error: that field is simply left for
    :meth:`EngineerBase.__init__` to resolve at instantiation.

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
        Number of constraints returned by :meth:`EngineerBase.constraints`.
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
        Penalty weight of :meth:`EngineerBase.default_penalty`.
    mixins : class or sequence of class, optional
        Extra bases inserted after the decorated class in the runtime class. Each
        mixin must derive from :class:`~enoppy.engineer.EngineerProblem`.
        Duplicates are removed, and a class may not be its own mixin.
    strict : bool, default True
        Validate names, counts, bounds, optima and objectives at decoration time.
        A private base (name starting with ``_``) may leave ``objectives`` to its
        subclasses. ``False`` keeps only the ``bounds``/``n_dims`` length check,
        which always runs.

    Returns
    -------
    callable
        A decorator that records the declaration and returns the concrete class.

    Raises
    ------
    TypeError
        If the decorated object is not a class, or a mixin is not a class.
    ValueError
        If the declaration is inconsistent and ``strict`` is enabled.

    Examples
    --------
    >>> @define(name="Cantilever beam", bounds=[(0.01, 100.0)] * 5, n_cons=1)
    ... class CantileverBeamProblem(EngineerProblem):
    ...     def objectives(self, x):
    ...         return np.array([0.6224 * np.sum(x)])
    """

    def wrap(cls: Any) -> Any:
        cls = _require_class(cls)
        mixin_bases = _normalise_mixins(mixins, cls)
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

        effective: dict[str, object] = {
            field: _effective(cls, key, mixin_bases, declared)
            for field, key, declared in (
                ("name", "_name", name),
                ("bounds", "_bounds", bounds),
                ("n_dims", "_n_dims", n_dims),
                ("n_objs", "_n_objs", n_objs),
                ("n_cons", "_n_cons", n_cons),
                ("n_eq_cons", "_n_eq_cons", n_eq_cons),
                ("n_ineq_cons", "_n_ineq_cons", n_ineq_cons),
                ("f_global", "_f_global", f_global),
                ("x_global", "_x_global", x_global),
            )
        }
        resolved: dict[str, object] = {field: _resolve(value, cls) for field, value in effective.items()}
        values: dict[str, object] = {field: None if value is _UNRESOLVED else value for field, value in resolved.items()}
        bounds_value = values["bounds"]
        dims_value = values["n_dims"]
        if bounds_value is not None and dims_value is not None:
            entries = len(bounds_value) if isinstance(bounds_value, Sized) else None
            if entries is not None and entries != dims_value:
                msg = f"bounds has {entries} entries but n_dims is {dims_value}"
                raise ValueError(msg)

        if strict:
            label = _label(cls)
            check_name(label, values["name"])
            check_counts(
                label,
                values["n_dims"],
                values["n_objs"],
                values["n_cons"],
                values["n_eq_cons"],
                values["n_ineq_cons"],
            )
            check_bounds(label, values["bounds"], values["n_dims"])
            check_optima(label, values["f_global"], values["x_global"], values["bounds"], values["n_dims"])
            if not cls.__name__.startswith("_") and not _implements_objectives(cls, mixin_bases):
                msg = f"{label}: objectives must be implemented by the class or a mixin"
                raise ValueError(msg)

        if issubclass(cls, EngineerBase) and not mixin_bases:
            return cls
        bases: tuple[type[Any], ...] = (cls, *mixin_bases)
        if not any(issubclass(base, EngineerBase) for base in mixin_bases):
            bases = (*bases, EngineerBase)
        namespace: dict[str, Any] = {
            "__module__": cls.__module__,
            "__qualname__": cls.__qualname__,
            "__doc__": cls.__doc__,
        }
        return type(cls.__name__, bases, namespace)

    return wrap
