#!/usr/bin/env python
# Created by "Thieu" at 16:39, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Abstract base class for engineering design problems."""

import abc
from collections.abc import Callable, Sequence
from typing import Any

import numpy as np


class _BoundsNotSetError(ValueError):
    """Raised when a problem subclass does not set its ``_bounds``."""

    def __init__(self) -> None:
        super().__init__("bounds are not set; subclasses must set _bounds")


class _NdimNotSetError(ValueError):
    """Raised when a problem subclass does not set its ``_n_dims``."""

    def __init__(self) -> None:
        super().__init__("n_dims is not set; subclasses must set _n_dims")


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
    n_fe : int
        The number of function evaluations that the object has been asked to calculate.
    """

    name = "Benchmark name"
    linear = False
    convex = True
    differentiable = True
    parametric = True

    def __init__(self) -> None:
        self._bounds: Sequence[tuple[float, float]] | np.ndarray | None = None
        self._n_dims: int | None = None
        self._n_objs: int = 1
        self._n_cons: int = 0
        self._n_ineq_cons: int = -1
        self._n_eq_cons: int = -1

        self.f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] = self.default_penalty
        self.f_global: float | None = None
        self.x_global: np.ndarray | None = None
        self.n_fe: int = 0
        self.paras: dict[str, Any] = {}
        self.epsilon: float = 1e-8
        self.w: float = 1e8

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the objective functions for a given set of input values."""
        return np.zeros(self.n_objs)

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the constraint functions for a given set of input values."""
        return np.zeros(self.n_cons)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the equality constraint functions for a given set of input values."""
        return np.zeros(0)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the values of the inequality constraint functions for a given set of input values."""
        return np.zeros(0)

    def get_paras(self) -> dict[str, Any]:
        """Return the parameters of the problem. Depended on function."""
        default = {
            "bounds": self._bounds,
            "n_dims": self._n_dims,
        }
        return {**default, **self.paras}

    @property
    def bounds(self) -> Sequence[tuple[float, float]] | np.ndarray:
        """
        The lower/upper bounds to be used for optimization problem. This a 2D-matrix of [lower, upper] array that contain the lower and upper.

        bounds for the problem. The problem should not be asked for evaluation outside these bounds. ``len(bounds) == n_dims``.
        """
        if self._bounds is None:
            raise _BoundsNotSetError
        return self._bounds

    @property
    def n_dims(self) -> int:
        """The dimensionality of the problem."""
        if self._n_dims is None:
            raise _NdimNotSetError
        return self._n_dims

    @property
    def n_objs(self) -> int:
        """The number of objective functions of the problem."""
        return self._n_objs

    @property
    def n_cons(self) -> int:
        """The number of constraint functions of the problem."""
        return self._n_cons

    @property
    def n_eq_cons(self) -> int:
        """The number of equality constraint functions of the problem."""
        return self._n_eq_cons

    @property
    def n_ineq_cons(self) -> int:
        """The number of inequality constraint functions of the problem."""
        return self._n_ineq_cons

    @property
    def lb(self) -> np.ndarray:
        """
        The lower bounds for the problem.

        Returns
        -------
        lb : 1D-vector
            The lower bounds for the problem
        """
        bounds = self.bounds
        if bounds is None:
            raise _BoundsNotSetError
        return np.array([x[0] for x in bounds])

    @property
    def ub(self) -> np.ndarray:
        """
        The upper bounds for the problem.

        Returns
        -------
        ub : 1D-vector
            The upper bounds for the problem
        """
        bounds = self.bounds
        if bounds is None:
            raise _BoundsNotSetError
        return np.array([x[1] for x in bounds])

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
        if len(x) != self._n_dims:
            msg = f"The length of solution should has {self._n_dims} variables!"
            raise ValueError(msg)

    def default_penalty(self, list_objs: np.ndarray, list_cons: np.ndarray) -> np.ndarray:
        """Apply the default penalty to the given objectives and constraints."""
        list_objs_new: np.ndarray = np.zeros_like(list_objs)
        for idx, val in enumerate(list_objs):
            temp = val + self.w * np.sum([max(0, f_con) for f_con in list_cons])
            list_objs_new[idx] = temp
        return list_objs_new

    def check_penalty_func(self, func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Set the penalty function used for evaluation."""
        if callable(func):
            self.f_penalty = func
        else:
            self.f_penalty = self.default_penalty

    @abc.abstractmethod
    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """
        Evaluate the benchmark function.

        Parameters
        ----------
        x : np.ndarray, list, tuple
            The candidate vector for evaluating the benchmark problem. Must have ``len(x) == self.n_dims``.

        Returns
        -------
        val : np.ndarray
              the evaluated benchmark function
        """

    def __call__(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution."""
        return self.evaluate(x)
