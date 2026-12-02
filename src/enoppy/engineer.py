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


class Engineer(abc.ABC):
    """
    Defines an abstract class for engineering design problems.

    All subclasses should implement the ``evaluate`` method for a particular problem.

    Attributes
    ----------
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

    name: ClassVar[str] = "Benchmark name"
    _bounds: ClassVar[Sequence[tuple[float, float]] | np.ndarray | None] = None
    _n_dims: ClassVar[int | None] = None
    _n_objs: ClassVar[int] = 1
    _n_cons: ClassVar[int] = 0
    _n_eq_cons: ClassVar[int] = -1
    _n_ineq_cons: ClassVar[int] = -1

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
        epsilon: float = 1e-4,
        w: float = 1e8,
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
            Number of constraints returned by :meth:`get_cons`; ``_n_cons`` when omitted.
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
        if bounds is None:
            declared = cls._bounds
            if declared is not None:
                # a private copy, so one instance cannot edit the class's bounds
                bounds = declared.copy() if isinstance(declared, np.ndarray) else tuple(declared)
        if n_dims is None:
            n_dims = cls._n_dims if cls._n_dims is not None else (len(bounds) if bounds is not None else None)
        if bounds is not None and n_dims is not None and len(bounds) != n_dims:
            msg = f"bounds has {len(bounds)} entries but n_dims is {n_dims}"
            raise ValueError(msg)

        self.__bounds: Sequence[tuple[float, float]] | np.ndarray | None = bounds
        self.__n_dims: int | None = n_dims
        self.__n_objs: int = cls._n_objs if n_objs is None else n_objs
        self.__n_cons: int = cls._n_cons if n_cons is None else n_cons
        self.__n_eq_cons: int = cls._n_eq_cons if n_eq_cons is None else n_eq_cons
        self.__n_ineq_cons: int = cls._n_ineq_cons if n_ineq_cons is None else n_ineq_cons
        self.__epsilon: float = epsilon
        self.__w: float = w
        self.__f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] = f_penalty if callable(f_penalty) else self.default_penalty

        self.f_global: float | None = getattr(self, "f_global", None)
        self.x_global: np.ndarray | None = getattr(self, "x_global", None)

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the constraint functions for a given set of input values."""
        return np.zeros(self.n_cons)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the equality constraint functions for a given set of input values."""
        return np.zeros(0)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the inequality constraint functions for a given set of input values."""
        return np.zeros(0)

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
    def get_objs(self, x: np.ndarray) -> np.ndarray:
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
        return self.f_penalty(self.get_objs(x), self.get_cons(x))

    def __call__(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution."""
        return self.evaluate(x)
