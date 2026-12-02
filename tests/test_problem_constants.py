"""Problem classes expose their constants as UPPER_CASE finals, and nothing else.

The checks are static on purpose: ``Final`` and ``ClassVar`` are what mypy
verifies, and this file is what stops the convention from eroding as problems are
added. Runtime enforcement is deliberately absent -- rebinding a class attribute
stays possible, editing a shared array does not.
"""

from __future__ import annotations

import abc
import ast
import importlib
import pathlib
import re
from typing import Any

import numpy as np

from enoppy.engineer import EngineerBase

ROOT = pathlib.Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "src" / "enoppy" / "paper_based"
#: written by @define or a subclass body, and read through a base property
SHAPE_KEYS = frozenset({"_name", "_bounds", "_n_dims", "_n_objs", "_n_cons", "_n_eq_cons", "_n_ineq_cons", "_f_global", "_x_global", "_epsilon", "_w"})
#: constants a subclass is meant to replace, so they cannot be Final
SHARED_KEYS = frozenset({"DIMS", "SIGNS", "SCALE", "EQ_RHS", "RC", "BEEF"})
#: the Cal_par box of RC07 keeps its name, because lb / ub are base properties
PRIVATE_EXCEPTIONS = frozenset({"_lb", "_ub"})
CONSTANT = re.compile(r"^[A-Z][A-Z0-9_]*$")


def _problem_classes() -> list[tuple[pathlib.Path, ast.ClassDef]]:
    """Return every problem class in the package, excluding the frozen legacy copy."""
    return [
        (path, node)
        for path in sorted(PACKAGE.rglob("*.py"))
        if "_legacy" not in str(path)
        for node in ast.parse(path.read_text(), mode="exec").body
        if isinstance(node, ast.ClassDef) and node.name.endswith("Problem")
    ]


def _binding_name(node: ast.stmt) -> str | None:
    """Return the single name a class-level statement binds, if any."""
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        return node.targets[0].id
    if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
        return node.target.id
    return None


def _annotation(node: ast.stmt) -> str:
    return ast.unparse(node.annotation) if isinstance(node, ast.AnnAssign) and node.annotation else ""


def _imported(path: pathlib.Path) -> Any:
    """Import a module of the package by its real dotted name."""
    return importlib.import_module(".".join(path.relative_to(ROOT / "src").with_suffix("").parts))


def _declared_problems() -> list[tuple[str, type]]:
    """Return (module name, problem class) for every problem class in the package."""
    out = []
    for path in sorted(PACKAGE.rglob("*.py")):
        if "_legacy" in str(path):
            continue
        imported = _imported(path)
        out += [(imported.__name__, obj) for name, obj in vars(imported).items() if isinstance(obj, type) and name.endswith("Problem") and obj.__module__ == imported.__name__]
    return out


def test_classes_were_found() -> None:
    """Guard against the scan silently matching nothing, which would pass every check below."""
    assert len(_problem_classes()) == 87


def test_constants_are_upper_case() -> None:
    """A constant reads as ``Problem.E1`` and follows ``^[A-Z][A-Z0-9_]*$``."""
    offenders = []
    for path, cls in _problem_classes():
        for node in cls.body:
            name = _binding_name(node)
            if name and name not in SHAPE_KEYS and name not in PRIVATE_EXCEPTIONS and not CONSTANT.match(name):
                offenders.append(f"{path.name}:{cls.name}.{name}")
    assert not offenders, f"constants outside UPPER_CASE: {offenders}"


def test_every_constant_is_annotated() -> None:
    """A constant carries a ClassVar or Final annotation, never a bare assignment."""
    offenders = [
        f"{path.name}:{cls.name}.{name}"
        for path, cls in _problem_classes()
        for node in cls.body
        if (name := _binding_name(node)) and name not in SHAPE_KEYS and _annotation(node) == ""
    ]
    assert not offenders, f"unannotated constants: {offenders}"


def test_only_the_shared_keys_are_class_variables() -> None:
    """ClassVar marks the handful of constants a subclass is allowed to replace."""
    wrong = []
    for path, cls in _problem_classes():
        for node in cls.body:
            name = _binding_name(node)
            if name is None or name in SHAPE_KEYS:
                continue
            annotation = _annotation(node) or "unannotated"
            expected = "ClassVar" if name in SHARED_KEYS else "Final"
            if not annotation.startswith(f"{expected}["):
                wrong.append(f"{path.name}:{cls.name}.{name} should be {expected}, is {annotation}")
    assert not wrong, "\n".join(wrong)


def test_no_constant_shadows_an_engineer_member() -> None:
    """A class attribute over a base property would silently change what callers read."""
    members = {name for name in dir(EngineerBase) if not name.startswith("__")}
    clashes = [f"{path.name}:{cls.name}.{name}" for path, cls in _problem_classes() for node in cls.body if (name := _binding_name(node)) and name in members]
    assert not clashes, f"constants shadowing Engineer members: {clashes}"


def _shared_bindings(obj: type) -> list[tuple[str, Any]]:
    """Return ``(owner, value)`` for every constant bound along ``obj``'s MRO.

    A problem's own namespace lives on the authored class that ``@define`` puts at
    ``__mro__[1]``; the generated class only holds the metadata. Reading
    ``vars(obj)`` alone would therefore find nothing to check.
    """
    bindings: list[tuple[str, Any]] = []
    for base in obj.__mro__:
        if base in (EngineerBase, abc.ABC, object):
            continue
        for key, value in vars(base).items():
            if key in SHAPE_KEYS or key.startswith(("_abc", "__")) or callable(value) or isinstance(value, property):
                continue
            bindings.append((f"{base.__module__}.{base.__qualname__}.{key}", value))
    return bindings


def test_constants_hold_immutable_values() -> None:
    """A shared value cannot be edited in place: scalars, tuples or frozen arrays."""
    offenders = []
    for _module, obj in _declared_problems():
        for where, value in _shared_bindings(obj):
            if isinstance(value, np.ndarray):
                if value.flags.writeable:
                    offenders.append(f"{where} is a writable array")
            elif not isinstance(value, (int, float, bool, str, bytes, tuple, frozenset)):
                offenders.append(f"{where} holds a mutable {type(value).__name__}")
    assert not offenders, "\n".join(offenders)


def test_every_problem_derives_from_problem_base() -> None:
    """Every problem names ``EngineerProblem`` as its only base; ``@define`` injects ``Engineer``."""
    offenders = [
        f"{path.relative_to(ROOT)}:{cls.name} has bases {[ast.unparse(base) for base in cls.bases]}"
        for path, cls in _problem_classes()
        if [ast.unparse(base) for base in cls.bases] != ["EngineerProblem"]
    ]
    assert not offenders, f"problem classes must derive from EngineerProblem alone: {offenders}"


def test_module_tables_are_read_only() -> None:
    """The shared input tables a problem reads are frozen as well."""
    offenders = sorted({f"{name}::{key}" for module, _cls in _declared_problems() for name, key in _writable_module_arrays(module)})
    assert not offenders, f"writable module arrays: {offenders}"


def _writable_module_arrays(dotted: str) -> list[tuple[str, str]]:
    """Return the module-level arrays that can still be written into."""
    module = importlib.import_module(dotted)
    return [(module.__name__, key) for key, value in vars(module).items() if isinstance(value, np.ndarray) and key.startswith("_") and value.flags.writeable]
