# Version 2026a

+ Split the declaration helpers into the `enoppy.functions` package: `define` lives in `enoppy.functions._define` and the new `Static` class (replacing `frozen`) in `enoppy.functions._static`, both re-exported from `enoppy.functions`. `enoppy.define` no longer exists, so a module name can no longer shadow the decorator. The package root exports `define`, `Static` and `EngineerProblem` for user code (`import enoppy as enp; @enp.define(...)` and `enp.Static[[...]]`), while library code imports from `enoppy.functions`
+ Problems are declared only through `enoppy.functions.define`: every problem now inherits `enoppy.engineer.EngineerProblem`, the concrete runtime base that supplies the engine, and shared private bases are passed through the new `mixins=` argument instead of being named as direct bases. Explicit `class X(EngineerBase)` is still accepted and returned unchanged, but no problem uses it
+ `define` validates the declaration at decoration time (`strict=True`, the default): name, counts, bounds and optima, plus a callable shape resolved and checked once when it can be. `strict=False` keeps only the always-on `bounds`/`n_dims` length check. There is **no** `of=` argument — use `mixins=` to attach a shared base
+ Restore `enoppy.utils`: `LabelEncoder` (`fit` / `transform` / `inverse_transform`) and the validators (`is_in_bound`, `is_str_in_list`, `check_int`, `check_float`, `check_str`, `check_bool`, `check_tuple_int`, `check_tuple_float`), with a docs page each. Intentional divergences from upstream: `transform` raises `ValueError` on unseen labels and `inverse_transform` on non-integer or out-of-range codes; bounds are inclusive for both tuple and list inputs; single-element tuples are accepted; `check_int` accepts integral floats (`3.0`) but rejects `3.5`

+ Migrate to the `uv` package structure with a `src/` layout
+ Switch to the hatchling build backend; version now sourced from `__VERSION__` in `src/enoppy/__init__.py`
+ Add Ruff configuration (replacing flake8) and a lint workflow
+ Add pytest and mypy configuration in `pyproject.toml`
+ Migrate GitHub Actions workflows to `uv` and add a docs (GitHub Pages) workflow
+ Move documentation to MkDocs with the Material theme, `mkdocstrings` API reference, and `.bib` citations via `mkdocs-bibtex`
+ Refactor `README.md` and remove the legacy Sphinx/ReadTheDocs configuration
+ Complete the RWCO 2020 test suite: all **57** CEC2020 problems are now implemented (`RC01`–`RC57`), ported from the official competition evaluator
+ Restructure `enoppy.paper_based.rwco_2020` as a package split by engineering area, with canonical `RCnn` aliases and an explicit `__all__`
+ Split `enoppy.paper_based.rwco_2020` into one module per problem class, named in snake_case after the class and grouped into the six engineering-area subpackages (`chemical`, `synthesis`, `mechanical`, `power`, `electronics`, `livestock`); package-level imports and the `RCnn` aliases are unchanged, the old area-module import paths work again, and the shared machinery lives in `_common`/`_matlab_helpers` plus the area-private `_power_flow`, `_sopwm` and `_livestock` modules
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
+ Encapsulate the `EngineerBase` base state: `bounds`, the dimension and constraint counts, `epsilon`, `w` and `f_penalty` are now private and configured through `super().__init__(...)`, with read-only properties; `check_penalty_func` is gone
+ Enable every Ruff rule family (`select = ["ALL"]`) with a documented ignore list, and run mypy in `strict` mode over `src/enoppy` and `tests`; annotate the whole codebase to match
+ Fix `Engineer.evaluate`/`__call__` return type (the penalty vector, not a `float`) and give the base class's optional state explicit types; `bounds` now raises a named `ValueError` subclass when a subclass forgets to set it
+ **Breaking**: remove `enoppy.utils.LabelEncoder` (restored later in this version — see the utilities entry above); `SpringProblem` and `ReinforcedConcreateBeamProblem` index their candidate list directly
+ **Breaking**: remove the short aliases (`WBP`, `CBP`, `SRP`, `CSP`, …) from `ihaoavoa_2022`, `moeosma_2023` and `pdo_2022`; they collided across papers (`CSP` was two different classes). Import the full class name; the CEC2020 `RC01`–`RC57` aliases stay
+ `Engineer.evaluate` is now concrete: it checks the solution, applies `amend_position`, then penalizes, and subclasses only implement `get_objs` (and `get_cons`). Ten classes previously skipped the amendment (`pdo_2022.GearTrainProblem`, `pdo_2022.SpeedReducerProblem`, `ihaoavoa_2022.RollingElementBearingProblem`, `moeosma_2023.SpeedReducerProblem`, and the seven RWCO synthesis classes), so a **raw continuous vector** passed to `evaluate` now scores on its rounded values; no recorded baseline value moves, because they all evaluate amended vectors
+ **Breaking**: problem constructors accept only `f_penalty`; the `bounds` and `epsilon` keywords were ignored and are gone
+ **Breaking**: remove `enoppy.utils.validator`, seven helpers with no caller in the package (restored later in this version — see the utilities entry above)
+ Problems declare their shape as class attributes (`_bounds`, `_n_dims`, `_n_cons`, `_n_eq_cons`, `_n_ineq_cons`, `f_global`) instead of repeating it in a constructor; the three internal parameterised bases keep one
+ `Engineer.__init__` treats an omitted count as `None` rather than as the default value, so a subclass can now state `n_objs=1`, `n_cons=0` or a split of `-1` explicitly; `f_global` and `x_global` declared on a class are kept, and an ndarray `_bounds` is copied per instance so one problem cannot edit another's box
+ `EngineerBase` now defaults `epsilon` to `1e-4`, the CEC2020 equality tolerance, so the classes that relied on the old `1e-8` default match the rest of the suite (no recorded objective changes)
+ Add `enoppy.functions.define`, a decorator that declares a problem's `name`, `bounds`, counts, `f_global`/`x_global`, `epsilon` and `w` as class attributes and returns the same class. Omitted arguments are not written, so a subclass of a shared base declares only what it changes; `bounds` and the counts also accept a callable taking the class, resolved per instantiation. All 87 problems are declared this way and no problem defines `__init__` any more
+ **Breaking**: `name`, `f_global` and `x_global` are declared as `_name`, `_f_global` and `_x_global` and exposed through read-only properties, like the rest of the base state. Reading `problem.name`, `problem.f_global` and `problem.x_global` is unchanged
+ **Breaking**: rename `Engineer.get_eq_cons` / `get_ineq_cons` to `equalities` / `inequalities`, completing the `objectives` / `constraints` pair; the old names stay on the base as delegating aliases. Every problem that overrode them now overrides the new names
+ **Breaking**: a problem's own constants are UPPER_CASE and annotated -- `Final` for the values a problem fixes, `ClassVar` for the few a shared base lets its subclasses replace (`DIMS`, `SIGNS`, `SCALE`, `EQ_RHS`, `RC`, `BEEF`). 201 bindings across the 87 problems moved: `SpringProblem.wire` is `WIRE`, `VibratingPlatformProblem.E1` stays `E1`, `PistonLeverProblem.Q` stays `Q`. `D`/`d` and `N`/`n` pairs keep a qualifier (`D_BALL`, `N_EXPONENT`) instead of folding into one name, and RC07's `_lb`/`_ub` stay underscored because `lb`/`ub` are base properties
+ Add `enoppy.functions.Static`, returning a read-only copy of an array, and use it for the array constants and the shared module tables (`_SIGNS_THREE_LEVEL`, `_IEEE_BOUNDS`, the wind-farm and truss tables), so a benchmark's data cannot be edited in place
+ `RC07` and the IEEE 30-bus box build their bounds in a module-level function instead of writing into a shared array while the class body runs
+ Remove the unused `n_cons_case` / `n_eq_cons_case` / `n_ineq_cons_case` attributes the livestock dairy classes inherited from the old constructors
+ Add `tests/test_problem_constants.py`, checking that every problem constant is UPPER_CASE, annotated, holds an immutable or frozen value, shadows no `EngineerBase` member, and that the shared module tables are read-only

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

