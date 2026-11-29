# Version 2026a

+ Migrate to the `uv` package structure with a `src/` layout
+ Switch to the hatchling build backend; version now sourced from `__VERSION__` in `src/enoppy/__init__.py`
+ Add Ruff configuration (replacing flake8) and a lint workflow
+ Add pytest and mypy configuration in `pyproject.toml`
+ Migrate GitHub Actions workflows to `uv` and add a docs (GitHub Pages) workflow
+ Move documentation to MkDocs with the Material theme, `mkdocstrings` API reference, and `.bib` citations via `mkdocs-bibtex`
+ Refactor `README.md` and remove the legacy Sphinx/ReadTheDocs configuration
+ Complete the RWCO 2020 test suite: all **57** CEC2020 problems are now implemented (`RC01`–`RC57`), ported from the official competition evaluator
+ Restructure `enoppy.paper_based.rwco_2020` as a package split by engineering area, with canonical `RCnn` aliases and an explicit `__all__`
+ Fix pre-existing RWCO deviations from the official benchmark: RC01/RC02 heat-exchanger formulas, the RC06/RC07 problem swap, RC11 dimensions, RC13 indices, RC14 constraint grouping, RC20 truss constraint, and the RC22–RC24 crashes
+ Ship the official CEC2020 input tables inside the package and load them through `importlib.resources`
+ Add golden-value regression tests against the pre-refactor behaviour plus structural checks for all 57 problems

---------------------------------------------------------------------

# Version 0.1.2.1

+ Updating dependencies such as NumPy and SciPy
+ Removing unnecessary external dependencies
+ Partial support for PyPy 3.11

---------------------------------------------------------------------

# Version 0.1.1

+ Add docs
+ Add tests
+ Add citation
+ Add Github Action
+ Add engineering problems from papers:
  + Prairie Dog Optimization Algorithm (pdo_2022)
  + A Test-suite of Non-Convex Constrained Optimization Problems from the Real-World and Some Baseline Results (rwco_2020)


---------------------------------------------------------------------

# Version 0.1.0 (First version)

+ Add project, Engineer class, utils module.
+ Add engineering problems from papers:
  + Multi‑objective equilibrium optimizer slime mould algorithm and its application in solving engineering problems (moeosma_2023)
  + IHAOAVOA: An improved hybrid aquila optimizer and African vultures optimization algorithm for global optimization problems (ihaoavoa_2022)

