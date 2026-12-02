# Contributing

Thanks for helping with `enoppy-core`. This page covers how branches and commits
are named here, and what has to pass before a change is merged.

## Setting up

```sh
uv sync --extra dev            # project + test/lint/type-check tools
uv run pytest                  # the test suite
```

Add `--extra docs` and `uv run sphinx-autobuild docs docs/_build/html --watch src` if you are working on the
documentation site.

## Branch names

Branch names begin with a prefix that says what kind of change the branch
holds. Use a short, lower-case, hyphen-separated description after the slash.

| Prefix | Use for | Example |
| --- | --- | --- |
| `development/` | A new capability or a substantive change to shipped behaviour: problems, data, tooling. | `development/problems`, `development/csv-data` |
| `refactoring/` | A restructure that should not change results: moving code, tightening types, renaming internals. | `refactoring/encapsulation` |
| `fixing/` | A bug fix: something that was wrong and now is not. | `fixing/rc22-crash` |

If a branch genuinely spans two prefixes, prefer two branches. A change is
easier to review when it is one thing.

> The `dev/refactoring` and `dev/v2026` branches predate this convention.

## Commits

Commits follow `type(scope): summary`, in the imperative mood, with the scope
naming the part of the package that changed:

```text
fix(moeosma, pdo, ihaoavoa): follow the source formulations, not the old code
refactor(core): encapsulate the Engineer base state
docs: describe the strict lint and type-check setup
data: convert the CEC2020 input tables to CSV
```

A `!` after the type (`refactor(core)!:`) marks a breaking change, and the
commit body says what breaks. Our history is written with an agent as a
co-author; keep the body focused on what changed and why, not on the process of
changing it.

## What has to pass

CI runs these on every pull request into `main`, on Python 3.10–3.14 across
Linux, macOS and Windows. Run them locally before opening a PR:

```sh
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy --config-file pyproject.toml
```

The full suite must pass, including the recorded baselines under
`tests/fixtures/`. If a deliberate change moves values, refresh them with
`uv run pytest --update-baseline` and explain the diff in the commit body —
never hand-edit a baseline CSV.

## Changing a formula

Read [`docs/formulations.md`](docs/formulations.md) first. It records which
source each module follows, what has been checked, and which quirks are kept on
purpose. Problems are grouped by the paper they come from, and the same problem
can exist in more than one module with a different formulation, so import by
full path and do not assume a single canonical version.

## Adding a problem

1. Add a module to the package for the source paper and define the class there.
   Re-export it from `__init__.py`, add its short alias, and list both in
   `__all__`.
2. Declare the shape with the `define` decorator, which sets the class
   attributes and returns the class unchanged:

   ```python
   from enoppy.engineer import EngineerProblem
   from enoppy.functions import define


   @define(name="My problem", bounds=[(0.0, 1.0)] * 3, n_cons=2)
   class MyProblem(EngineerProblem): ...
   ```

   Omit any argument the class should inherit; a problem that reuses a base's
   shape declares only `name` and `f_global`. A value that depends on the class
   itself takes a callable: `bounds=lambda cls: [(0.0, 10.0)] * cls.DIMS`.
   Passing the shape to `super().__init__(...)` still works and is what a class
   with genuinely computed behaviour uses. Bounds and counts are private to
   `EngineerBase` and exposed read-only; do not assign them from a subclass.
3. Implement `objectives`, and `constraints` when the problem is constrained, keeping
   the `g(x) <= 0` convention. Fold equalities as `abs(h) - 1e-4`.
4. Declare any constant the formula reads as UPPER_CASE and `Final`:

   ```python
   from typing import ClassVar, Final

   import numpy as np

   from enoppy.engineer import EngineerProblem
   from enoppy.functions import Static, define


   @define(name="My problem", bounds=lambda cls: [(0.0, 1.0)] * cls.DIMS, n_dims=lambda cls: cls.DIMS)
   class MyProblem(EngineerProblem):
       DIMS: ClassVar[int] = 3  # a subclass replaces this one
       LOAD: Final[int] = 1500  # this one is fixed
       TABLE: Final[np.ndarray] = Static[[1.0, 2.0, 3.0]]
   ```

   `ClassVar` is only for a base's key that a subclass is meant to replace —
   mypy rejects an override of a `Final`, and rejects writing either of them
   through an instance. Names stay UPPER_CASE even when the paper writes `D` and
   `d` for two different quantities; the pair becomes `D` and `D_BALL`. Tables
   are tuples; arrays go through `Static[...]` from `enoppy.functions`, which
   returns a read-only copy so a shared table cannot be edited in place.
   `tests/test_problem_constants.py` checks every problem class in the package
   against this rule.
5. Add the class to `tests/paper_based/test_package_layout.py` and record its
   baseline.
