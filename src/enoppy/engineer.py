#!/usr/bin/env python
# Created by "Thieu" at 16:39, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Abstract base class for engineering design problems."""

import abc
from collections.abc import Callable, Sequence
from typing import ClassVar

import numpy as np


class EngineerBase(abc.ABC):
    """
    Defines an abstract class for engineering design problems.

    All subclasses should implement the ``evaluate`` method for a particular problem.

    The shape and the optima are declared privately (``_name``, ``_bounds``,
    ``_n_dims``, ...) by :func:`~enoppy.functions.define` or as class attributes,
    and every one of them is exposed read-only here. The constants a problem
    formula reads are UPPER_CASE ``Final`` attributes, so no solver or caller
    edits a benchmark through an instance of it.

    Attributes
    ----------
    name : str
        The human-readable name of the problem, declared as ``_name``.
    bounds : list
        The lower/upper bounds of the problem. This a 2D-matrix of [lower, upper] array that contain the lower and upper bounds.
        By default, each problem has its own bounds. But user can try to put different bounds to test the problem.
    n_dims : int
        The dimensionality of the problem. It is calculated from bounds
    lb : np.ndarray
        The lower bounds for the problem
    ub : np.ndarray
        The upper bounds for the problem
    f_global : float
        The global optimum of the evaluated function.
    x_global : np.ndarray
        A list of vectors that provide the locations of the global minimum.
        Note that some problems have multiple global minima, not all of which may be listed.
    """

    _name: ClassVar[str] = "Benchmark name"
    _bounds: ClassVar[Sequence[tuple[float, float]] | np.ndarray | None] = None
    _n_dims: ClassVar[int | None] = None
    _n_objs: ClassVar[int] = 1
    _n_cons: ClassVar[int] = 0
    _n_eq_cons: ClassVar[int] = -1
    _n_ineq_cons: ClassVar[int] = -1
    _f_global: ClassVar[float | None] = None
    _x_global: ClassVar[np.ndarray | None] = None
    _epsilon: ClassVar[float | None] = None
    _w: ClassVar[float | None] = None

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        n_dims: int | None = None,
        n_objs: int | None = None,
        n_cons: int | None = None,
        n_eq_cons: int | None = None,
        n_ineq_cons: int | None = None,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float | None = None,
        w: float | None = None,
    ) -> None:
        """
        Configure the problem's tolerance and penalty.

        The shape comes from the class attributes (``_bounds``, ``_n_dims`` and
        the constraint counts). Any of them may be passed here instead, which is
        how the shared bases compute a shape from their own constants.

        Parameters
        ----------
        f_penalty : callable, optional
            Custom ``f(objectives, constraints)``; :meth:`default_penalty` when omitted.
        n_dims : int, optional
            Number of decision variables; derived from ``bounds`` when omitted.
        n_objs : int, optional
            Number of objective functions; ``_n_objs`` when omitted.
        n_cons : int, optional
            Number of constraints returned by :meth:`constraints`; ``_n_cons`` when omitted.
        n_eq_cons : int, optional
            Number of equality constraints; ``_n_eq_cons`` when omitted.
        n_ineq_cons : int, optional
            Number of inequality constraints; ``_n_ineq_cons`` when omitted.
        bounds : sequence of tuple or np.ndarray, optional
            One ``(lower, upper)`` pair per variable; required before evaluation.
        epsilon : float, default 1e-4
            Tolerance used when folding equalities into inequalities.
        w : float, default 1e8
            Penalty weight of :meth:`default_penalty`.
        """
        cls = type(self)

        def declared(key: str, given: object) -> object:
            """Resolve one shape value: argument, then class attribute, then default.

            A class attribute may be a callable taking the class, which is how a
            base shared by several problems declares a shape that depends on its
            subclasses.
            """
            if given is not None:
                return given
            value = getattr(cls, key, None)
            return value(cls) if callable(value) else value

        bounds = declared("_bounds", bounds)  # type: ignore[assignment]
        if bounds is not None and not isinstance(bounds, np.ndarray):
            # a private copy, so one instance cannot edit the class's bounds
            bounds = tuple((float(pair[0]), float(pair[1])) for pair in bounds)
        elif bounds is not None:
            bounds = bounds.copy()
        n_dims = declared("_n_dims", n_dims)  # type: ignore[assignment]
        if n_dims is None and bounds is not None:
            n_dims = len(bounds)
        if bounds is not None and n_dims is not None and len(bounds) != n_dims:
            msg = f"bounds has {len(bounds)} entries but n_dims is {n_dims}"
            raise ValueError(msg)

        self.__bounds: Sequence[tuple[float, float]] | np.ndarray | None = bounds
        self.__n_dims: int | None = n_dims
        self.__n_objs: int = declared("_n_objs", n_objs)  # type: ignore[assignment]
        self.__n_cons: int = declared("_n_cons", n_cons)  # type: ignore[assignment]
        self.__n_eq_cons: int = declared("_n_eq_cons", n_eq_cons)  # type: ignore[assignment]
        self.__n_ineq_cons: int = declared("_n_ineq_cons", n_ineq_cons)  # type: ignore[assignment]
        self.__epsilon: float = epsilon if epsilon is not None else (cls._epsilon if cls._epsilon is not None else 1e-4)
        self.__w: float = w if w is not None else (cls._w if cls._w is not None else 1e8)
        self.__f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] = f_penalty if callable(f_penalty) else self.default_penalty

        self.__f_global: float | None = cls._f_global
        known = cls._x_global
        self.__x_global: np.ndarray | None = np.asarray(known).copy() if known is not None else None

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the constraint functions for a given set of input values."""
        return np.zeros(self.n_cons)

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the constraint values; superseded by :meth:`constraints`."""
        return self.constraints(x)

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the equality constraint functions for a given set of input values."""
        return np.zeros(0)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the inequality constraint functions for a given set of input values."""
        return np.zeros(0)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the equality values; superseded by :meth:`equalities`."""
        return self.equalities(x)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the inequality values; superseded by :meth:`inequalities`."""
        return self.inequalities(x)

    @property
    def bounds(self) -> Sequence[tuple[float, float]] | np.ndarray:
        """
        The lower/upper bounds to be used for optimization problem. This a 2D-matrix of [lower, upper] array that contain the lower and upper.

        bounds for the problem. The problem should not be asked for evaluation outside these bounds. ``len(bounds) == n_dims``.
        """
        if self.__bounds is None:
            msg = "bounds are not set; declare _bounds on the problem class"
            raise ValueError(msg)
        return self.__bounds

    @property
    def n_dims(self) -> int:
        """The dimensionality of the problem."""
        if self.__n_dims is None:
            msg = "n_dims is not set; declare _bounds, _n_dims or both on the problem class"
            raise ValueError(msg)
        return self.__n_dims

    @property
    def n_objs(self) -> int:
        """The number of objective functions of the problem."""
        return self.__n_objs

    @property
    def n_cons(self) -> int:
        """The number of constraint functions of the problem."""
        return self.__n_cons

    @property
    def n_eq_cons(self) -> int:
        """The number of equality constraint functions of the problem."""
        return self.__n_eq_cons

    @property
    def n_ineq_cons(self) -> int:
        """The number of inequality constraint functions of the problem."""
        return self.__n_ineq_cons

    @property
    def epsilon(self) -> float:
        """Tolerance used when folding equality constraints into inequalities."""
        return self.__epsilon

    @property
    def w(self) -> float:
        """Penalty weight applied by :meth:`default_penalty`."""
        return self.__w

    @property
    def f_penalty(self) -> Callable[[np.ndarray, np.ndarray], np.ndarray]:
        """The penalty function used by :meth:`evaluate`."""
        return self.__f_penalty

    @property
    def name(self) -> str:
        """The human-readable name of the problem, declared as ``_name``."""
        return self._name

    @property
    def f_global(self) -> float | None:
        """Best-known objective value, ``None`` when unpublished."""
        return self.__f_global

    @property
    def x_global(self) -> np.ndarray | None:
        """A known location of the optimum, as a per-instance copy."""
        return self.__x_global

    @property
    def lb(self) -> np.ndarray:
        """
        The lower bounds for the problem.

        Returns
        -------
        lb : 1D-vector
            The lower bounds for the problem
        """
        return np.array([x[0] for x in self.bounds])

    @property
    def ub(self) -> np.ndarray:
        """
        The upper bounds for the problem.

        Returns
        -------
        ub : 1D-vector
            The upper bounds for the problem
        """
        return np.array([x[1] for x in self.bounds])

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """
        Amend position to fit the format of the problem.

        Parameters
        ----------
        x : np.ndarray
            The current position (solution)
        """
        return x

    def create_solution(self) -> np.ndarray:
        """
        Create a random solution for the current problem.

        Returns
        -------
        solution: np.ndarray
            The random solution
        """
        return np.random.uniform(self.lb, self.ub)

    def check_solution(self, x: np.ndarray) -> None:
        """
        Raise the error if the problem size is not equal to the solution length.

        Parameters
        ----------
        x : np.ndarray
            The solution
        """
        if len(x) != self.__n_dims:
            msg = f"The length of solution should has {self.__n_dims} variables!"
            raise ValueError(msg)

    def default_penalty(self, list_objs: np.ndarray, list_cons: np.ndarray) -> np.ndarray:
        """Apply the default penalty to the given objectives and constraints."""
        list_objs_new: np.ndarray = np.zeros_like(list_objs)
        for idx, val in enumerate(list_objs):
            temp = val + self.__w * np.sum([max(0, f_con) for f_con in list_cons])
            list_objs_new[idx] = temp
        return list_objs_new

    @abc.abstractmethod
    def objectives(self, x: np.ndarray) -> np.ndarray:
        """
        Compute the objective functions of the problem.

        Parameters
        ----------
        x : np.ndarray
            The candidate vector, amended to the problem's discrete format.

        Returns
        -------
        np.ndarray
            One value per objective.
        """

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the objective values; superseded by :meth:`objectives`."""
        return self.objectives(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """
        Evaluate the benchmark function, applying the penalty to the constraints.

        The candidate is amended to the problem's discrete format first, so a
        class whose ``amend_position`` rounds variables is evaluated on the
        rounded values whatever the caller passes.

        Parameters
        ----------
        x : np.ndarray, list, tuple
            The candidate vector for evaluating the benchmark problem. Must have ``len(x) == self.n_dims``.

        Returns
        -------
        val : np.ndarray
            The penalized objective vector
        """
        self.check_solution(x)
        x = self.amend_position(x, self.lb, self.ub)
        return self.f_penalty(self.objectives(x), self.constraints(x))

    def __call__(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution."""
        return self.evaluate(x)


class EngineerProblem(EngineerBase):
    """Base class for every problem declared with :func:`enoppy.functions.define`.

    A problem subclasses this and implements :meth:`~Engineer.objectives`; the
    decorator records the name, box and counts and attaches any shared
    ``mixins``. The concrete :meth:`objectives` below is only a stand-in so a
    problem whose objective comes from a mixin is still instantiable; a class
    that supplies no objective of its own is rejected at decoration time by
    ``@define(strict=True)`` and would otherwise raise ``NotImplementedError``
    when evaluated.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Raise because the problem implements no objective of its own.

        Parameters
        ----------
        x : np.ndarray
            Candidate vector; unused.

        Returns
        -------
        np.ndarray
            Never returns.

        Raises
        ------
        NotImplementedError
            Always, unless a subclass or a mixin overrides this method.
        """
        msg = f"{type(self).__name__} must implement objectives() or declare a mixin that does"
        raise NotImplementedError(msg)
