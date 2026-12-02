"""The package root re-exports the declaration API without module/function clashes."""

from __future__ import annotations

import importlib.util
import types
from typing import ClassVar

import numpy as np

import enoppy
from enoppy import EngineerProblem, Static, define
from enoppy.engineer import EngineerProblem as EngineerProblemFromModule
from enoppy.functions import Static as StaticFromPackage
from enoppy.functions import define as define_from_package


def test_root_reexports_are_the_same_objects() -> None:
    """The facade points at the implementation objects."""
    assert define is define_from_package
    assert Static is StaticFromPackage
    assert EngineerProblem is EngineerProblemFromModule
    assert enoppy.define is define
    assert enoppy.Static is Static
    assert enoppy.EngineerProblem is EngineerProblem
    assert enoppy.__all__ == ["EngineerProblem", "Static", "define"]


def test_declaration_api_has_no_shadowing_modules() -> None:
    """The old module paths are gone and the remaining names are distinct."""
    assert importlib.util.find_spec("enoppy.define") is None
    assert importlib.util.find_spec("enoppy.functions.define") is None
    assert isinstance(enoppy.functions, types.ModuleType)
    assert callable(define)
    assert isinstance(Static, type)


@define(name="Root-declared problem", bounds=[(0.0, 1.0)] * 2, n_cons=0)
class RootDeclaredProblem(EngineerProblem):
    """A problem declared through the package-root API."""

    Q: ClassVar[np.ndarray] = Static[[1.0, 2.0]]

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the sum of the decision variables."""
        return np.array([np.sum(x)])


def test_root_api_declares_a_working_problem() -> None:
    """The root-imported decorator and ``Static`` produce a usable problem."""
    problem = RootDeclaredProblem()
    assert problem.name == "Root-declared problem"
    assert problem.Q.tolist() == [1.0, 2.0]
    assert not problem.Q.flags.writeable
    np.testing.assert_allclose(problem.evaluate(np.array([1.0, 2.0])), [3.0])
