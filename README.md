# enoppy-core

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg?style=flat-square)](https://www.gnu.org/licenses/gpl-3.0)
![PyPI - Version](https://img.shields.io/pypi/v/enoppy-core?style=flat-square)
![PyPI - Implementation](https://img.shields.io/pypi/implementation/enoppy-core?style=flat-square)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/enoppy-core?style=flat-square)
![PyPI - Wheel](https://img.shields.io/pypi/wheel/enoppy-core?style=flat-square)
![GitHub Release Date](https://img.shields.io/github/release-date/ltsim/enoppy-core.svg?style=flat-square)
![PyPI - Downloads](https://img.shields.io/pypi/dm/enoppy-core?style=flat-square)

![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/ltsim/enoppy-core/publish.yml?style=flat-square&logo=pypi&label=Publish)
![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/ltsim/enoppy-core/test.yml?style=flat-square&logo=pytest&label=Testing)
![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/ltsim/enoppy-core/type.yml?style=flat-square&logo=mypy&label=Type-checking)
![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/ltsim/enoppy-core/lint.yml?style=flat-square&logo=ruff&label=Linting)
![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/ltsim/enoppy-core/docs.yml?style=flat-square&logo=githubpages&label=Docs)

**82 real-world engineering optimization problems in Python — 57 of them the
complete IEEE CEC2020 constrained benchmark.**

This library is a fork of [ENOPPY](https://github.com/thieu1995/enoppy), refactored
for current Python and NumPy. Every problem is a constrained engineering design or
process problem taken from a CEC competition or a peer-reviewed paper, and every
problem exposes the same small interface, so a solver can be pointed at any of them
without adapters.

| | |
|---|---|
| **Problems** | 82 total: 57 CEC2020 + 25 paper-based |
| **Dimensions** | 2 → 158 decision variables |
| **Constraints** | 1 → 148 inequalities/equalities |
| **Dependencies** | NumPy ≥ 2.0.2, SciPy ≥ 1.15.3 |
| **Python** | 3.10 – 3.14 |
| **License** | GPLv3 |
| **Docs** | https://ltsim.github.io/enoppy-core/ |

## Installation

```sh
pip install enoppy-core        # from PyPI
uv add enoppy-core             # or with uv
pip install git+https://github.com/ltsim/enoppy-core   # latest from GitHub
```

```python
>>> import enoppy
>>> enoppy.__VERSION__
'2026a'
```

## Quick start

The 57 CEC2020 problems are addressed by their official benchmark code:

```python
import numpy as np

from enoppy.paper_based.rwco_2020 import RC01, RC34, RC57

problem = RC01()  # Heat Exchanger Network Design (case 1)
print(problem.name)  # official name
print(problem.n_dims, problem.n_cons)  # 9 variables, 8 constraints
print(problem.f_global)  # best-known optimum from the paper
print(problem.lb, problem.ub)  # search range, one bound per variable

x = np.asarray(problem.create_solution(), dtype=float)  # random point in range
problem.objectives(x)  # objective vector
problem.constraints(x)  # constraints, <= 0 means feasible
problem.evaluate(x)  # penalized fitness (what a solver minimizes)
```

Every code also has a descriptive name, and each problem lives in its own module
named after the class, grouped into one subpackage per engineering area:

```python
from enoppy.paper_based.rwco_2020 import BlendingPoolingSeparationProblem
from enoppy.paper_based.rwco_2020.chemical.blending_pooling_separation import BlendingPoolingSeparationProblem
from enoppy.paper_based.rwco_2020.mechanical.welded_beam_design import WeldedBeamDesignProblem
```

The paper-based problems keep their original class names:

```python
from enoppy.paper_based.moeosma_2023 import SpeedReducerProblem
from enoppy.paper_based.pdo_2022 import WeldedBeamProblem  # a different formulation

problem = SpeedReducerProblem()
print(problem.lb, problem.ub, problem.n_dims, problem.n_objs, problem.n_cons)
print(problem.evaluate(problem.create_solution()))
```

> Problem names repeat across papers — `WeldedBeamProblem`, `SpeedReducerProblem`,
> `CantileverBeamProblem` and `MultiProductBatchPlantProblem` each exist in two or
> three modules with different formulations. Always import by full module path.

## The problem catalogue

### CEC2020 real-world constrained suite (`enoppy.paper_based.rwco_2020`)

57 problems, ported from the [official competition evaluator](https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation)
and validated against the published optima. `D` = decision variables,
`C` = constraints.

#### Industrial chemical processes

| Code | Class | Problem | D | C |
| --- | --- | --- | --- | --- |
| RC01 | `HeatExchangerNetworkDesignCase1Problem` | Heat Exchanger Network Design (case 1) | 9 | 8 |
| RC02 | `HeatExchangerNetworkDesignCase2Problem` | Heat Exchanger Network Design (case 2) | 11 | 9 |
| RC03 | `OptimalOperationAlkylationUnitProblem` | Optimal Operation of Alkylation Unit | 7 | 14 |
| RC04 | `ReactorNetworkDesignProblem` | Reactor Network Design | 6 | 5 |
| RC05 | `HaverlyPoolingProblem` | Haverly's Pooling Problem | 9 | 6 |
| RC06 | `BlendingPoolingSeparationProblem` | Blending-Pooling-Separation Problem | 38 | 32 |
| RC07 | `PropaneIsobutaneNButaneNonsharpSeparationProblem` | Propane, Isobutane, n-Butane Nonsharp Separation | 48 | 38 |

#### Process synthesis and design

| Code | Class | Problem | D | C |
| --- | --- | --- | --- | --- |
| RC08 | `ProcessSynthesis01Problem` | Process Synthesis Problem (case 1) | 2 | 2 |
| RC09 | `ProcessSynthesisAndDesignProblem` | Process Synthesis and Design Problem | 3 | 2 |
| RC10 | `ProcessFlowSheetingProblem` | Process Flow Sheeting Problem | 3 | 3 |
| RC11 | `TwoReactorProblem` | Two-Reactor Problem | 7 | 8 |
| RC12 | `ProcessSynthesis02Problem` | Process Synthesis Problem (case 2) | 7 | 9 |
| RC13 | `ProcessDesignProblem` | Process Design Problem | 5 | 3 |
| RC14 | `MultiProductBatchPlantProblem` | Multi-Product Batch Plant | 10 | 10 |

#### Mechanical engineering

| Code | Class | Problem | D | C |
| --- | --- | --- | --- | --- |
| RC15 | `WeightMinimizationSpeedReducerProblem` | Weight Minimization of a Speed Reducer | 7 | 11 |
| RC16 | `OptimalDesignIndustrialRefrigerationSystemProblem` | Optimal Design of Industrial Refrigeration System | 14 | 15 |
| RC17 | `TensionCompressionSpringDesignProblem` | Tension/Compression Spring Design (case 1) | 3 | 4 |
| RC18 | `PressureVesselDesignProblem` | Pressure Vessel Design | 4 | 4 |
| RC19 | `WeldedBeamDesignProblem` | Welded Beam Design | 4 | 5 |
| RC20 | `ThreeBarTrussDesignProblem` | Three-Bar Truss Design | 2 | 3 |
| RC21 | `MultipleDiskClutchBrakeDesignProblem` | Multiple Disk Clutch Brake Design | 5 | 8 |
| RC22 | `PlanetaryGearTrainDesignOptimizationProblem` | Planetary Gear Train Design Optimization | 9 | 11 |
| RC23 | `StepConePulleyProblem` | Step-Cone Pulley Problem | 5 | 11 |
| RC24 | `RobotGripperProblem` | Robot Gripper Problem | 7 | 7 |
| RC25 | `HydrostaticThrustBearingDesignProblem` | Hydro-Static Thrust Bearing Design | 4 | 7 |
| RC26 | `FourStageGearBoxProblem` | Four-Stage Gear Box Problem | 22 | 86 |
| RC27 | `TenBarTrussDesignProblem` | 10-Bar Truss Design | 10 | 3 |
| RC28 | `RollingElementBearingProblem` | Rolling Element Bearing | 10 | 9 |
| RC29 | `GasTransmissionCompressorDesignProblem` | Gas Transmission Compressor Design | 4 | 1 |
| RC30 | `TensionCompressionSpringCase2DesignProblem` | Tension/Compression Spring Design (case 2) | 3 | 8 |
| RC31 | `GearTrainDesignProblem` | Gear Train Design Problem | 4 | 2 |
| RC32 | `HimmelblauConstrainedProblem` | Himmelblau's Function (constrained) | 5 | 6 |
| RC33 | `TopologyOptimizationProblem` | Topology Optimization | 30 | 30 |

#### Power systems

| Code | Class | Problem | D | C |
| --- | --- | --- | --- | --- |
| RC34 | `OptimalSizingSinglePhaseDGPhaseBalancingProblem` | Optimal Sizing of Single-Phase DG (Phase Balancing) | 118 | 108 |
| RC35 | `OptimalSizingDGActivePowerLossProblem` | Optimal Sizing of DG (Active Power Loss) | 153 | 148 |
| RC36 | `OptimalSizingDGCapacitorsReactivePowerLossProblem` | Optimal Sizing of DG and Capacitors (Reactive Power Loss) | 158 | 148 |
| RC37 | `OptimalPowerFlowActivePowerLossProblem` | Optimal Power Flow (Min. Active Power Loss) | 126 | 116 |
| RC38 | `OptimalPowerFlowFuelCostProblem` | Optimal Power Flow (Min. Fuel Cost) | 126 | 116 |
| RC39 | `OptimalPowerFlowLossAndFuelCostProblem` | Optimal Power Flow (Active Power Loss and Fuel Cost) | 126 | 116 |
| RC40 | `MicrogridPowerFlowIslandedProblem` | Microgrid Power Flow (Islanded Case) | 76 | 76 |
| RC41 | `MicrogridPowerFlowGridConnectedProblem` | Microgrid Power Flow (Grid-Connected Case) | 74 | 74 |
| RC42 | `OptimalDroopControllerActivePowerLossProblem` | Optimal Setting of Droop Controller (Active Power Loss) | 86 | 76 |
| RC43 | `OptimalDroopControllerReactivePowerLossProblem` | Optimal Setting of Droop Controller (Reactive Power Loss) | 86 | 76 |
| RC44 | `WindFarmLayoutProblem` | Wind Farm Layout Problem | 30 | 91 |

#### Power electronics

| Code | Class | Problem | D | C |
| --- | --- | --- | --- | --- |
| RC45 | `SOPWMThreeLevelInverterProblem` | SOPWM for 3-Level Inverters | 25 | 25 |
| RC46 | `SOPWMFiveLevelInverterProblem` | SOPWM for 5-Level Inverters | 25 | 25 |
| RC47 | `SOPWMSevenLevelInverterProblem` | SOPWM for 7-Level Inverters | 25 | 25 |
| RC48 | `SOPWMNineLevelInverterProblem` | SOPWM for 9-Level Inverters | 30 | 30 |
| RC49 | `SOPWMElevenLevelInverterProblem` | SOPWM for 11-Level Inverters | 30 | 30 |
| RC50 | `SOPWMTirteenLevelInverterProblem` | SOPWM for 13-Level Inverters | 30 | 30 |

#### Livestock feed ration optimization

| Code | Class | Problem | D | C |
| --- | --- | --- | --- | --- |
| RC51 | `LivestockFeedRationBeefCattleCase1Problem` | Beef Cattle (case 1) | 59 | 15 |
| RC52 | `LivestockFeedRationBeefCattleCase2Problem` | Beef Cattle (case 2) | 59 | 15 |
| RC53 | `LivestockFeedRationBeefCattleCase3Problem` | Beef Cattle (case 3) | 59 | 15 |
| RC54 | `LivestockFeedRationBeefCattleCase4Problem` | Beef Cattle (case 4) | 59 | 15 |
| RC55 | `LivestockFeedRationDairyCattleCase1Problem` | Dairy Cattle (case 1) | 64 | 7 |
| RC56 | `LivestockFeedRationDairyCattleCase2Problem` | Dairy Cattle (case 2) | 64 | 7 |
| RC57 | `LivestockFeedRationDairyCattleCase3Problem` | Dairy Cattle (case 3) | 64 | 7 |

### Paper-based problems

| Module | Problems | Highlights |
| --- | --- | --- |
| `enoppy.paper_based.ihaoavoa_2022` | 5 | Tension/compression spring, welded beam, cantilever beam, speed reducer, rolling element bearing |
| `enoppy.paper_based.moeosma_2023` | 8 | Speed reducer, spring, hydrostatic thrust bearing, vibrating platform, car side impact, water resources, bulk carriers, multi-product batch plant |
| `enoppy.paper_based.pdo_2022` | 12 | Welded beam, pressure vessel, compression spring, speed reducer, three-bar truss, gear train, cantilever beam, I-beam, tubular column, piston lever, corrugated bulkhead, reinforced concrete beam |

## The `EngineerBase` interface

Every problem is declared with `@define` and inherits
`enoppy.engineer.EngineerProblem`, the concrete base that supplies the engine.
An instance of any problem is an `EngineerBase`. The interface is deliberately
small: bounds in, objectives and constraints out.

| Member | Meaning |
| --- | --- |
| `name` | the problem's human-readable name |
| `bounds` | list of `(lower, upper)` pairs, one per variable |
| `lb` / `ub` | NumPy arrays of the lower / upper bounds |
| `n_dims` | number of decision variables |
| `n_objs` | number of objectives (1 for every problem here) |
| `n_cons` / `n_ineq_cons` / `n_eq_cons` | total / inequality / equality constraint counts |
| `f_global` | best-known objective value |
| `x_global` | known location(s) of the optimum, when published |
| `create_solution()` | uniform random point inside the bounds |
| `amend_position(x)` | repair hook for integer / discrete variables |
| `check_solution(x)` | raises `ValueError` on a dimension mismatch |
| `objectives(x)` | objective vector |
| `constraints(x)` | constraint vector, feasible when `<= 0` |
| `equalities(x)` / `inequalities(x)` | the raw equality / inequality parts |
| `evaluate(x)` | penalized scalar fitness, what a solver minimizes |
| `__call__(x)` | alias for `evaluate(x)` |

Every member above is read-only. A problem declares its shape privately —
`_name`, `_bounds`, `_n_dims`, `_f_global`, `_x_global`, `_epsilon`, `_w` — and
the base exposes each one through a property, so no caller or solver can retune
a benchmark through an instance of it. `get_objs`, `get_cons`, `get_eq_cons` and
`get_ineq_cons` are the original ENOPPY spellings of `objectives`,
`constraints`, `equalities` and `inequalities`; they delegate to the new names and
are kept for callers that already use them.

### Declaring a problem with `@define`

A new problem inherits `EngineerProblem` from `enoppy.engineer` and implements
`objectives` (and `constraints` when constrained). `EngineerProblem` is `object` at
runtime, so it declares nothing; the `@define` decorator supplies the real
`EngineerBase` base and records the name, box and counts as private class attributes:

```python
from enoppy.define import define
from enoppy.engineer import EngineerProblem


@define(name="Cantilever beam design problem", bounds=[(0.01, 100.0)] * 5, n_cons=1)
class CantileverBeamProblem(EngineerProblem):
    def objectives(self, x): ...
    def constraints(self, x): ...
```

The decorated class is returned unchanged when it declares no mixins. With
`mixins=` the decorator returns a class whose bases are `(decorated class,
*mixins)`, so the problem's own methods win over the shared base, which in turn
wins over `EngineerProblem`. The class keeps the original name, module, qualified
name and docstring, so pickling, `isinstance` and introspection behave as usual.
An explicit `class X(Engineer)` also works, though a problem source should derive
from `EngineerProblem`.

Keyword-only arguments: `name`, `bounds`, `n_dims`, `n_objs`, `n_cons`,
`n_eq_cons`, `n_ineq_cons`, `f_global`, `x_global`, `epsilon`, `w`, `mixins`, and
`strict`.

**Every argument is optional, and an omitted one is not written** — the class
keeps what its parent or a mixin declared. A problem that only changes the
objective of a shared base passes that base through `mixins=` and declares just
what it changes:

```python
@define(mixins=(_IEEEThirtyBusProblem,), name="Optimal Power Flow (Minimization of Fuel Cost)", f_global=F_GLOBAL[38])
class OptimalPowerFlowFuelCostProblem(EngineerProblem): ...
```

`mixins` accepts one class or a sequence of classes. They are inserted after the
decorated class in the runtime bases, so the shared `objectives`/`constraints`
resolve without the problem naming the base itself. Duplicates are dropped, and a
class may not be its own mixin.

`bounds`, `n_dims`, `n_objs`, `n_cons`, `n_eq_cons` and `n_ineq_cons` may also be
a callable taking the class, resolved per instantiation. That is how a base
shared by several problems declares a shape that depends on its subclasses:

```python
@define(
    mixins=(_SOPWMInverterProblem,),
    name="SOPWM inverter",
    bounds=lambda cls: [(0.0, 90.0)] * cls.DIMS,
    n_dims=lambda cls: cls.DIMS,
)
class SOPWMThreeLevelInverterProblem(EngineerProblem):
    DIMS: ClassVar[int] = 25
```

With `strict=True` (the default) the callable is also called once at decoration
time and its result is validated. A callable that cannot resolve yet — for
example because it reads a constant a later subclass supplies — is not an error:
that field is left for `Engineer.__init__` to resolve at instantiation.
`strict=False` keeps only the `bounds`/`n_dims` length check, which always runs.

`bounds` and `x_global` are copied or frozen per instance, so one problem can
never edit another's box. The private attributes the decorator writes
(`_bounds`, `_n_dims`, ...) can be declared directly instead, and the base
constructor still accepts the same values — the decorator is sugar, not a second
mechanism. `f_penalty` stays injectable through the inherited constructor. There
is no `of=` argument: mixing in a shared base is what `mixins=` is for.

### Problem constants are UPPER_CASE and final

Everything else a problem defines — material data, load cases, published
coefficients — is an upper-case constant:

```python
@define(name="Piston lever design problem", bounds=..., n_cons=7)
class PistonLeverProblem(EngineerProblem):
    L: Final[float] = 240.0
    P: Final[int] = 1500
    theta: Final[float] = np.pi / 4

    def objectives(self, x):
        return ... self.L * self.P ...
```

`Final` is the check: mypy rejects writing `problem.L`, and rejects a subclass
that replaces it. A constant a base shares with its subclasses is declared
`ClassVar` instead, which still forbids writing through an instance; that is how
`DIMS`, `SIGNS`, `SCALE`, `EQ_RHS`, `RC` and `BEEF`, the per-case keys of the
shared SOPWM and livestock bases, are declared. Values are immutable too —
tuples for tables, and arrays through `enoppy.define.frozen`, which hands back a
copy with `flags.writeable` cleared.

Three spellings keep more than the bare upper-cased symbol, because a straight
fold would collide: the rolling bearing's ball diameter is `D_BALL` against pitch
diameter `D`, the hydrostatic bearing's exponent is `N_EXPONENT` against speed
`N`, and RC07's Cal_par box stays `_lb` / `_ub` since `lb` and `ub` are base
properties. `tests/test_problem_constants.py` enforces the whole convention
across all 87 problems.

### Feasibility convention

- inequalities are written as `g(x) <= 0`
- equalities `h(x) = 0` are folded into `|h(x)| - 1e-4 <= 0`, the CEC2020 rule
- integer variables are rounded **inside** the evaluator, so a continuous vector
  still yields the same value the official black box would return

### Default and custom penalties

`evaluate` combines objectives and constraints with
`f + w * sum(max(0, g))`, `w = 1e8`. A different scheme is injected through the
constructor as `f_penalty`:

```python
import numpy as np
from enoppy.paper_based.moeosma_2023 import HTBP


def penalty_func(objectives, constraints):
    constraints[constraints < 0] = 0
    return np.sum(objectives) + 1e5 * np.sum(constraints**2)


problem = HTBP(f_penalty=penalty_func)
print(problem.evaluate(problem.create_solution()))
```

## Using a problem with an optimizer

`evaluate` returns a scalar fitness, so any minimizer can drive it directly:

```python
import numpy as np
from scipy.optimize import differential_evolution
from enoppy.paper_based.rwco_2020 import RC19

problem = RC19()

result = differential_evolution(
    lambda x: float(problem.evaluate(np.asarray(x, dtype=float)).ravel()[0]),
    bounds=list(zip(problem.lb, problem.ub, strict=True)),
    seed=0,
)

print(result.fun, "published optimum:", problem.f_global)
```

For large problems (RC35–RC43 reach 158 variables and 148 constraints), pre-screen
with `problem.constraints` — the default penalty is `1e8` per unit of violation, so
infeasible points dominate the landscape.

## Utilities

`enoppy.utils` carries small standalone helpers; they are not part of the
`EngineerBase` interface.

`LabelEncoder` maps categorical labels to integer indices:

```python
from enoppy.utils import LabelEncoder

encoder = LabelEncoder()
codes = encoder.fit_transform(["b", "a", "b"])  # array([1, 0, 1])
encoder.inverse_transform(codes)  # array(['b', 'a', 'b'])
```

`transform` raises `ValueError` on an unseen label instead of inventing a code,
`inverse_transform` raises on a non-integer or out-of-range code, and both raise
while the encoder is unfitted. `unique_labels` and `label_to_index` expose the
learned vocabulary.

The validators (`is_in_bound`, `is_str_in_list`, `check_int`, `check_float`,
`check_str`, `check_bool`, `check_tuple_int`, `check_tuple_float`) return the
validated value and raise `ValueError` otherwise:

```python
from enoppy.utils import check_int, is_in_bound

check_int("layers", 3.0, bound=(1, 10))  # 3
is_in_bound(10, (0, 10))  # True — inclusive for tuples and lists
```

Semantics worth knowing: bounds are inclusive for tuple **and** list inputs;
single-element tuples are accepted where a sequence is expected; `check_int`
accepts integral floats (`3.0`) but rejects booleans and `3.5`; `check_float`
accepts integers but rejects booleans.

## Development

This project uses `uv` with a `src/` layout:

```sh
uv sync --extra dev --extra docs   # project + dev + docs dependencies
uv run pytest                      # 711 tests: structure, golden values, optima, baselines
uv run ruff check .                # lint
uv run ruff format --check .       # formatting (CI enforces it)
uv run mypy --config-file pyproject.toml
uv run sphinx-autobuild docs docs/_build/html --watch src   # live-reload local documentation
uv run sphinx-build -b html -W docs docs/_build/html        # build static documentation
```

Linting is Ruff with `select = ["ALL"]` and a documented ignore list; mypy runs
in `strict` mode over `src/` and `tests/`.

The CEC2020 implementations are checked three ways: structural metadata against the
official evaluator, golden values from the pre-refactor module, and independent
global re-solves that must reproduce the published optima. See
[`tests/paper_based/`](tests/paper_based/) and
[`docs/api/rwco_2020.md`](docs/api/rwco_2020.md).

The other 25 problems have recorded baselines in `tests/fixtures/<module>/`
(refresh with `uv run pytest --update-baseline` and review the diff). Baselines
catch drift, not wrong formulas; see the
[formulation notes](docs/formulations.md) for what has been checked.

## References and citation

The CEC2020 suite is described in:

> Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S. (2020).
> *A test-suite of non-convex constrained optimization problems from the real-world
> and some baseline results.* Swarm and Evolutionary Computation, 56, 100693.
> <https://doi.org/10.1016/j.swevo.2020.100693>

Definitions are ported from the organizers' code,
<https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation>.

If you use this library, please cite it and the original ENOPPY project:

```bibtex
@software{nguyen_van_thieu_2023_7953207,
  author    = {Nguyen Van Thieu},
  title     = {ENOPPY: A Python Library for Engineering Optimization Problems},
  year      = 2023,
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.7953206},
  url       = {https://github.com/thieu1995/enoppy}
}
```

The full bibliography of every implemented problem is in
[`references.bib`](references.bib) and rendered in the
[docs](https://ltsim.github.io/enoppy-core/references/).

## License

GPLv3. See [LICENSE.md](LICENSE.md). Keep the upstream author headers intact when
redistributing.

---

* Maintained by: [LTSIM](mailto:tsim@cucei.udg.mx) @ 2026
* Developed by: [Thieu](mailto:nguyenthieu2102@gmail.com?Subject=enoppy_QUESTIONS) @ 2023
