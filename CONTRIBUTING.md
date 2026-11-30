# Contributing

Thanks for helping with `enoppy-core`. This page covers how branches and commits
are named here, and what has to pass before a change is merged.

## Setting up

```sh
uv sync --extra dev            # project + test/lint/type-check tools
uv run pytest                  # the test suite
```

Add `--extra docs` and `uv run mkdocs serve` if you are working on the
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
2. Declare the shape through the base constructor:
   `super().__init__(n_dims=..., n_objs=..., n_cons=..., bounds=..., f_penalty=f_penalty)`.
   Bounds and counts are private to `Engineer` and exposed read-only; do not
   assign them from a subclass.
3. Implement `get_objs`, and `get_cons` when the problem is constrained, keeping
   the `g(x) <= 0` convention. Fold equalities as `abs(h) - 1e-4`.
4. Add the class to `tests/paper_based/test_package_layout.py` and record its
   baseline.
