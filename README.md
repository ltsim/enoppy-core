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

82 engineering optimization problems in Python, including all 57 constrained benchmarks from the IEEE CEC2020 real-world suite.

`enoppy-core` is a fork of [ENOPPY](https://github.com/thieu1995/enoppy) updated for Python 3.10+ and NumPy 2. Every problem comes from a CEC competition or peer-reviewed publication and exposes the same interface (`objectives`, `constraints`, `evaluate`), so any solver can run against any problem without adapters.

| | |
|---|---|
| **Problems** | 82 across 4 papers |
| **Dimensions** | 2 → 158 decision variables |
| **Constraints** | 0 → 148 inequalities/equalities |
| **Dependencies** | NumPy ≥ 2.0.2, SciPy ≥ 1.15.3 |
| **Python** | 3.10 – 3.14 |
| **License** | GPLv3 |
| **Docs** | <https://ltsim.github.io/enoppy-core/> |

## Installation

```sh
pip install enoppy-core                                  # from PyPI
uv add enoppy-core                                       # or with uv
pip install git+https://github.com/ltsim/enoppy-core     # latest from GitHub
```

```python
>>> import enoppy
>>> enoppy.__VERSION__
'2026a'
```

## Quick start

### CEC2020 problems (`enoppy.paper_based.rwco_2020`)

Import any of the 57 CEC2020 benchmarks by its `RC01`–`RC57` code or class name:

```python
import numpy as np
from enoppy.paper_based.rwco_2020 import RC01

problem = RC01()  # Heat Exchanger Network Design (case 1): 9 dims, 8 cons, f_global=189.3116
x = np.asarray(problem.create_solution(), dtype=float)
objs = problem.objectives(x)  # shape (1,)
cons = problem.constraints(x)  # shape (8,), feasible when <= 0
fitness = problem.evaluate(x)  # shape (1,)
```

### Paper-based problems

```python
from enoppy.paper_based.moeosma_2023 import SpeedReducerProblem
from enoppy.paper_based.pdo_2022 import WeldedBeamProblem

sr = SpeedReducerProblem()  # 7 dims, 2 objs, 11 cons
wb = WeldedBeamProblem()  # 4 dims, 1 obj, 7 cons
print(sr.evaluate(sr.create_solution()))
print(wb.evaluate(wb.create_solution()))
```

> **Note:** Problem names repeat across papers (`SpeedReducerProblem`, `WeldedBeamProblem`, `CantileverBeamProblem`, `MultiProductBatchPlantProblem`). Always import by full module path.

### Running with `scipy.optimize.differential_evolution`

`evaluate` returns a penalized objective vector (shape `(1,)` for single-objective problems), so converting it to `float` lets SciPy and other minimizers optimize it directly:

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

### Custom penalty function

Pass `f_penalty` to the problem constructor to override the default penalty (`f + 1e8 * sum(max(0, g))`):

```python
import numpy as np
from enoppy.paper_based.moeosma_2023 import HydrostaticThrustBearingProblem


def penalty_func(objectives, constraints):
    violations = np.maximum(0.0, constraints)
    return float(np.sum(objectives) + 1e5 * np.sum(violations**2))


problem = HydrostaticThrustBearingProblem(f_penalty=penalty_func)
print(problem.evaluate(problem.create_solution()))
```

## Problem catalogue

All 82 problems are grouped by source publication:

| Suite | Location | Problems | Variables (`D`) | Constraints (`C`) |
|---|---|---|---|---|
| **RWCO 2020** | `enoppy.paper_based.rwco_2020` | 57 | 2 – 158 | 1 – 148 |
| **iHAOAVOA 2022** | `enoppy.paper_based.ihaoavoa_2022` | 5 | 3 – 10 | 1 – 11 |
| **MOEOSMA 2023** | `enoppy.paper_based.moeosma_2023` | 8 | 3 – 10 | 5 – 11 |
| **PDO 2022** | `enoppy.paper_based.pdo_2022` | 12 | 2 – 7 | 0 – 11 |
| **Total** | | **82** | **2 – 158** | **0 – 148** |

Full problem descriptions, mathematical formulations, and usage conventions are in the Sphinx documentation:

- Problem catalogue: [docs/problems/index.md](docs/problems/index.md) ([hosted](https://ltsim.github.io/enoppy-core/problems/))
- Usage and mathematical conventions: [docs/usage.md](docs/usage.md)

## Custom problems & interface

Every problem instance implements `enoppy.engineer.EngineerBase`, which exposes read-only metadata (`name`, `bounds`, `lb`, `ub`, `n_dims`, `n_objs`, `n_cons`, `n_eq_cons`, `n_ineq_cons`, `f_global`, `x_global`), evaluation methods (`objectives`, `constraints`, `equalities`, `inequalities`, `create_solution`, `amend_position`, `check_solution`, `evaluate`, `__call__`), and upstream aliases (`get_objs`, `get_cons`, `get_eq_cons`, `get_ineq_cons`).

- **Conventions**: Inequalities follow `g(x) <= 0`; equalities are folded as `|h(x)| - 1e-4 <= 0` (`epsilon = 1e-4`); the default penalty is `f + w * sum(max(0, g))` with `w = 1e8`.
- **Defining a problem**: Subclass `enoppy.EngineerProblem` and decorate with `@enoppy.define(name=..., bounds=..., n_cons=..., ...)` (using `enoppy.Static` / `Final` for immutable constants and `mixins=` for shared bases).

See [docs/custom-problems.md](docs/custom-problems.md) for the full guide.

## Utilities

`enoppy.utils` provides standalone helpers outside the `EngineerBase` interface:

- **`LabelEncoder`**: Maps categorical labels to integer indices (`fit`, `transform`, `inverse_transform`, `unique_labels`, `label_to_index`), raising `ValueError` on unseen labels, out-of-range codes, or unfitted calls.
- **Validators**: `is_in_bound`, `is_str_in_list`, `check_int`, `check_float`, `check_str`, `check_bool`, `check_tuple_int`, and `check_tuple_float` return the validated value or raise `ValueError`.

## Development

This project uses `uv` with a `src/` layout:

```sh
uv sync --extra dev --extra docs                                # project + dev + docs dependencies
uv run pytest                                                   # 887 tests
uv run ruff check .                                             # lint (select = ["ALL"])
uv run ruff format --check .                                    # formatting check
uv run mypy --config-file pyproject.toml                        # strict type checking (python_version = 3.12)
uv run sphinx-autobuild docs docs/_build/html --watch src       # live-reload local docs
uv run sphinx-build -b html -W docs docs/_build/html            # build static docs
```

For test suites, CEC2020 verification details, and known formulation notes or discrepancies, see [`tests/paper_based/`](tests/paper_based/), [`docs/api/rwco_2020.md`](docs/api/rwco_2020.md), and [`docs/formulations.md`](docs/formulations.md).

## References and citation

The CEC2020 real-world constrained suite is described in:

> Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S. (2020).
> *A test-suite of non-convex constrained optimization problems from the real-world and some baseline results.*
> Swarm and Evolutionary Computation, 56, 100693.
> <https://doi.org/10.1016/j.swevo.2020.100693>

Definitions are ported from the official competition code: <https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation>.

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

The complete bibliography for all implemented problems is in [`references.bib`](references.bib) and rendered at <https://ltsim.github.io/enoppy-core/references/>.

## License

GPLv3. See [`LICENSE.md`](LICENSE.md). Keep the upstream author headers intact when redistributing.

---

* Maintained by: [LTSIM](mailto:tsim@cucei.udg.mx) @ 2026
* Developed by: [Thieu](mailto:nguyenthieu2102@gmail.com?Subject=enoppy_QUESTIONS) @ 2023
