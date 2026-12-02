# Creating Custom Problems

You can define your own benchmark or real-world optimization problem by subclassing {py:class}`~enoppy.engineer.EngineerProblem` and decorating the class with {py:func}`~enoppy.functions.define`.

The decorator writes your problem's shape into the private attributes that {py:class}`~enoppy.engineer.EngineerBase` reads (`_name`, `_bounds`, `_n_dims`, `_n_cons`, …) and exposes them as read-only properties so instances cannot accidentally mutate shared metadata.

## 1. Minimal Problem

At minimum, declare `name`, `bounds`, and `n_cons` (or `n_objs` if multi-objective) with `@define`, then implement `objectives(self, x)` and, if constrained, `constraints(self, x)`. When `n_dims` is omitted, `@define` derives it automatically from `len(bounds)`.

```python
from typing import Final

import numpy as np

import enoppy as enp
from enoppy import EngineerProblem


@enp.define(
    name="Cantilever Bar",
    bounds=[(0.1, 10.0), (0.1, 10.0)],
    n_objs=1,
    n_cons=1,
)
class CantileverBarProblem(EngineerProblem):
    """Minimize cross-sectional area subject to a stress limit."""

    MAX_STRESS: Final[float] = 250.0
    LOAD: Final[float] = 1000.0

    def objectives(self, x: np.ndarray) -> np.ndarray:
        return np.array([x[0] * x[1]], dtype=float)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        stress = self.LOAD / (x[0] * x[1])
        # Feasibility convention: g(x) <= 0
        return np.array([stress - self.MAX_STRESS], dtype=float)


problem = CantileverBarProblem()
x0 = problem.create_solution()
fitness = problem.evaluate(x0)  # or simply: problem(x0)
```

## 2. Parameters of `@define`

Every argument to {py:func}`~enoppy.functions.define` is keyword-only and optional. Any omitted parameter is left unset so it can be inherited from a parent class, a mixin, or the engine default.

| Parameter | Type | Default / Behavior |
| --- | --- | --- |
| `name` | `str` | Human-readable problem name exposed as `problem.name`. |
| `bounds` | `Sequence[tuple[float, float]] \| np.ndarray \| Callable` | `(lower, upper)` pairs per variable. Sequences are copied so instances never share mutable bounds. |
| `n_dims` | `int \| Callable` | Number of decision variables; derived from `bounds` when omitted. |
| `n_objs` | `int \| Callable` | Number of objective functions (defaults to `1` on `EngineerBase`). |
| `n_cons` | `int \| Callable` | Total number of constraints returned by `constraints(x)`. |
| `n_eq_cons` | `int \| Callable` | Number of equality constraints. |
| `n_ineq_cons` | `int \| Callable` | Number of inequality constraints. |
| `f_global` | `float` | Published global optimum value, exposed as `problem.f_global`. |
| `x_global` | `np.ndarray` | Published optimal decision vector, exposed as `problem.x_global`. |
| `epsilon` | `float` | Equality tolerance $\varepsilon$ (defaults to `1e-4`). |
| `w` | `float` | Default additive penalty weight (defaults to `1e8`). |
| `mixins` | `type \| Sequence[type]` | Shared `EngineerProblem` base classes attached after the decorated class. |
| `strict` | `bool` | Validates names, bounds, counts, optima, and `objectives` at decoration time (default `True`). |

## 3. Immutable Class Constants (`Final` and `Static`)

Declare problem parameters as `UPPER_CASE` `Final` attributes so type checkers reject accidental mutation. For array-valued tables or matrices, wrap them with {py:class}`~enoppy.functions.Static` so NumPy marks them read-only:

```python
from typing import Final

import numpy as np

import enoppy as enp
from enoppy import EngineerProblem


@enp.define(name="Weighted Sum", bounds=[(0.0, 1.0)] * 3, n_cons=0)
class WeightedSumProblem(EngineerProblem):
    WEIGHTS: Final[np.ndarray] = enp.Static[[0.2, 0.5, 0.3]]

    def objectives(self, x: np.ndarray) -> np.ndarray:
        return np.array([float(np.dot(self.WEIGHTS, x))])
```

## 4. Discrete and Integer Variables (`amend_position`)

When a problem has integer or discrete catalogue variables, override `amend_position(self, x, lb=None, ub=None)`. Always copy `x` before modifying it so callers' candidate vectors are not mutated in place:

```python
import numpy as np
import enoppy as enp
from enoppy import EngineerProblem


@enp.define(name="Discrete Box", bounds=[(1.0, 10.0), (0.5, 5.0)], n_cons=0)
class DiscreteBoxProblem(EngineerProblem):
    def amend_position(
        self,
        x: np.ndarray,
        lb: np.ndarray | None = None,
        ub: np.ndarray | None = None,
    ) -> np.ndarray:
        amended = np.array(x, dtype=float, copy=True)
        amended[0] = np.round(amended[0])  # integer first variable
        return amended

    def objectives(self, x: np.ndarray) -> np.ndarray:
        return np.array([x[0] ** 2 + x[1] ** 2])
```

## 5. Shared Bases (`mixins`) and Dynamic Shapes

For families of related problems, put common logic in a private base class and attach it with `mixins=`. Any of `bounds`, `n_dims`, `n_objs`, `n_cons`, `n_eq_cons`, or `n_ineq_cons` can be a callable taking `cls`, which is resolved per instantiation:

```python
from typing import ClassVar

import numpy as np

import enoppy as enp
from enoppy import EngineerProblem


@enp.define(
    name="Parameterized Sphere",
    bounds=lambda cls: [(-5.0, 5.0)] * cls.DIMS,
    n_cons=0,
)
class _SphereBase(EngineerProblem):
    DIMS: ClassVar[int] = 2

    def objectives(self, x: np.ndarray) -> np.ndarray:
        return np.array([float(np.sum(x**2))])


@enp.define(mixins=(_SphereBase,), name="10-D Sphere", f_global=0.0)
class TenDSphereProblem(EngineerProblem):
    DIMS: ClassVar[int] = 10
```

## 6. Custom Penalty Functions

By default, `evaluate(x)` combines objectives and constraints with `default_penalty`:

$$
F(x) = \sum_{r=1}^{M} f_r(x) + w \sum_{j=1}^{m + p} \max\big(0,\, g_j(x)\big),
$$

with $w = 10^8$. To use a different constraint-handling rule, pass `f_penalty` when instantiating your problem:

```python
def quadratic_penalty(objs: np.ndarray, cons: np.ndarray) -> float:
    violations = np.maximum(0.0, cons)
    return float(np.sum(objs) + 1e5 * np.sum(violations**2))


problem = CantileverBarProblem(f_penalty=quadratic_penalty)
```
