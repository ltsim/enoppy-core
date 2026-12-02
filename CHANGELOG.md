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
+ Store those input tables as CSV (`data/*.csv`, exact re-serialisation of the official `.txt` files) and load them with `np.loadtxt(..., delimiter=",")`; see `data/README.md`
+ Add golden-value regression tests against the pre-refactor behaviour plus structural checks for all 57 problems
+ Fix crashes in `moeosma_2023` `SpringProblem` and `pdo_2022` `ReinforcedConcreateBeamProblem`; their `amend_position` now returns a copy
+ Fix `pdo_2022.WeldedBeamProblem.n_cons` (11 -> 7, the number of constraints computed)
+ Fix `pdo_2022.SpeedReducerProblem` fifth bound, written as the 3-tuple `(7.3, 8, 3)` (upper bound 8 -> 8.3)
+ **Values change**, `ihaoavoa_2022.SpeedReducerProblem`: `g6` uses `+ 157.5e6` (was always NaN) and the objective coefficient is `0.7854` (was `0.7584`), both as in the IHAOAVOA paper
+ **Values change**, `moeosma_2023.SpeedReducerProblem`: `g10` and `g11` drop an extra `- 1`, as in the MOEOSMA authors' code
+ **Values change**, `moeosma_2023.VibratingPlatformProblem`: layer constants and `sqrt(|EI/mu|)` follow the MOEOSMA authors' code; no more NaN objectives
+ **Values change**, `moeosma_2023.SpringProblem`: spring index `C = x2/x1` (was always 1), as in the MOEOSMA authors' code
+ **Values and shape change**, `moeosma_2023.MultiProductBatchPlantProblem`: rebuilt with 10 bounds and 10 constraints, matching the MOEOSMA authors' code (it raised `IndexError`)
+ **Values change**, `pdo_2022.ReinforcedConcreateBeamProblem`: cost coefficient `29.4` (was `2.9`), after Prayogo et al. 2017; not checked against the PDO paper
+ **Values change**, `pdo_2022.WeldedBeamProblem`: polar moment `J` follows the Coello form; not checked against the PDO paper
+ Add recorded baselines for the 25 non-CEC2020 problems; `pytest --update-baseline` now refreshes these and the CEC2020 files
+ Add a "Formulation notes" documentation page listing sources, kept quirks and known discrepancies
+ Restructure `ihaoavoa_2022`, `moeosma_2023`, `pdo_2022` and `_rwco_2020_legacy` into packages with one module per class; class and alias import paths are unchanged, but `__module__` is now the submodule
+ **Breaking**: remove `Engineer.n_fe`, the function-evaluation counter; `evaluate` no longer mutates the problem, and callers tracking an evaluation budget must count calls themselves
+ Encapsulate the `Engineer` base state: `bounds`, the dimension and constraint counts, `epsilon`, `w` and `f_penalty` are now private and configured through `super().__init__(...)`, with read-only properties; `check_penalty_func` is gone
+ Enable every Ruff rule family (`select = ["ALL"]`) with a documented ignore list, and run mypy in `strict` mode over `src/enoppy` and `tests`; annotate the whole codebase to match
+ Fix `Engineer.evaluate`/`__call__` return type (the penalty vector, not a `float`) and give the base class's optional state explicit types; `bounds` now raises a named `ValueError` subclass when a subclass forgets to set it
+ **Breaking**: remove `enoppy.utils.LabelEncoder`; `SpringProblem` and `ReinforcedConcreateBeamProblem` index their candidate list directly
+ **Breaking**: remove the short aliases (`WBP`, `CBP`, `SRP`, `CSP`, …) from `ihaoavoa_2022`, `moeosma_2023` and `pdo_2022`; they collided across papers (`CSP` was two different classes). Import the full class name; the CEC2020 `RC01`–`RC57` aliases stay
+ `Engineer.evaluate` is now concrete: it checks the solution, applies `amend_position`, then penalizes, and subclasses only implement `get_objs` (and `get_cons`). Ten classes previously skipped the amendment (`pdo_2022.GearTrainProblem`, `pdo_2022.SpeedReducerProblem`, `ihaoavoa_2022.RollingElementBearingProblem`, `moeosma_2023.SpeedReducerProblem`, and the seven RWCO synthesis classes), so a **raw continuous vector** passed to `evaluate` now scores on its rounded values; no recorded baseline value moves, because they all evaluate amended vectors
+ **Breaking**: problem constructors accept only `f_penalty`; the `bounds` and `epsilon` keywords were ignored and are gone
+ **Breaking**: remove `enoppy.utils.validator`, seven helpers with no caller in the package
+ Problems declare their shape as class attributes (`_bounds`, `_n_dims`, `_n_cons`, `_n_eq_cons`, `_n_ineq_cons`, `f_global`) instead of repeating it in a constructor; the three internal parameterised bases keep one
+ `Engineer.__init__` treats an omitted count as `None` rather than as the default value, so a subclass can now state `n_objs=1`, `n_cons=0` or a split of `-1` explicitly; `f_global` and `x_global` declared on a class are kept, and an ndarray `_bounds` is copied per instance so one problem cannot edit another's box
+ `Engineer` now defaults `epsilon` to `1e-4`, the CEC2020 equality tolerance, so the classes that relied on the old `1e-8` default match the rest of the suite (no recorded objective changes)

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

