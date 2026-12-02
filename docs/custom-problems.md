# Creating Custom Problems

You can define your own benchmark or real-world optimization problem by
subclassing {py:class}`~enoppy.engineer.EngineerProblem` and decorating the class
with {py:func}`~enoppy.define.define`.

The decorator writes the problem's shape into the private attributes that
{py:class}`~enoppy.engineer.EngineerBase` reads (`_name`, `_bounds`, `_n_dims`,
`_n_cons`, …) and exposes them as read-only properties, so an instance cannot
edit the metadata it shares with its siblings.

## 1. Minimal problem

Declare `name`, `bounds` and `n_cons` (or `n_objs` for a multi-objective
problem) with `@define`, then implement `objectives` and, when constrained,
`constraints`. A constraint value `<= 0` means the constraint holds. `n_dims` is
derived from `len(bounds)` when omitted.

```python
from typing import Final

import numpy as np

from enoppy.define import define
from enoppy.engineer import EngineerProblem


@define(name="Cantilever Bar", bounds=[(0.1, 10.0), (0.1, 10.0)], n_objs=1, n_cons=1)
class CantileverBarProblem(EngineerProblem):
    """Minimize the cross-sectional area under a stress limit."""

    MAX_STRESS: Final[float] = 250.0
    LOAD: Final[float] = 1000.0

    def objectives(self, x: np.ndarray) -> np.ndarray:
        return np.array([x[0] * x[1]], dtype=float)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        stress = self.LOAD / (x[0] * x[1])
        return np.array([stress - self.MAX_STRESS], dtype=float)


problem = CantileverBarProblem()
x0 = problem.create_solution()
problem.objectives(x0)  # objective vector
problem.constraints(x0)  # g(x) <= 0 means feasible
problem.evaluate(x0)  # penalized fitness, or simply problem(x0)
```

## 2. Parameters of `@define`

Every argument is keyword-only and optional. A value you leave out is **not
written**, so the class inherits it from its parent or from the engine default;
a problem that only renames a shared base states just `name` and `f_global`.

| Parameter | Type | Behaviour |
| --- | --- | --- |
| `name` | `str` | Human-readable name, exposed as `problem.name`. |
| `bounds` | `Sequence[tuple[float, float]] \| np.ndarray \| Callable` | One `(lower, upper)` pair per variable. A sequence is copied, so instances never share a mutable box. |
| `n_dims` | `int \| Callable` | Number of decision variables; `len(bounds)` when omitted. |
| `n_objs` | `int \| Callable` | Number of objectives. |
| `n_cons` | `int \| Callable` | Number of constraints returned by `constraints(x)`. |
| `n_eq_cons` | `int \| Callable` | Number of equality constraints among them. |
| `n_ineq_cons` | `int \| Callable` | Number of inequality constraints among them. |
| `f_global` | `float` | Best-known objective value, exposed as `problem.f_global`. |
| `x_global` | `np.ndarray` | A known location of the optimum, exposed as `problem.x_global`. |
| `epsilon` | `float` | Equality tolerance; `1e-4`, the CEC2020 rule, when omitted. |
| `w` | `float` | Penalty weight of `default_penalty`; `1e8` when omitted. |
| `mixins` | `type \| Sequence[type]` | Shared bases attached after the decorated class; see section 5. |
| `strict` | `bool` | Validate names, counts, bounds, optima and objectives at decoration time; `True` by default. |

`strict=False` skips the decoration-time checks, but the `bounds`/`n_dims` length
check always runs.

## 3. Immutable class constants

A constant lives on the class, so every instance and every later subclass shares
it. Declare it `UPPER_CASE` and {py:class}`typing.Final` so type checkers reject
assignment, and wrap an array-valued table with {py:func}`~enoppy.define.frozen`
so NumPy rejects writes into it:

```python
from typing import Final

import numpy as np

from enoppy.define import frozen

WEIGHTS: Final[np.ndarray] = frozen([0.2, 0.5, 0.3])
```

`frozen` copies the value first, so the array you passed in stays writable while
the class attribute does not:

```python
WEIGHTS[0] = 1.0  # ValueError: assignment destination is read-only
```

## 4. Discrete and integer variables

Override `amend_position` when a variable is discrete. The base calls it at the
start of `evaluate`, so the objectives and constraints always see the amended
vector:

```python
def amend_position(self, x: np.ndarray, lb=None, ub=None) -> np.ndarray:
    """Round the continuous candidate onto the discrete grid."""
    return np.round(x)
```

Round the way the source formulation does: MATLAB's `round` is
round-half-away-from-zero, which is not `np.trunc`.

## 5. Shared bases (`mixins`) and shapes that depend on the class

Put the logic that several problems share in a private base and attach it with
`mixins=`. The mixin is inserted after the decorated class, so the problem's own
methods win; it must derive from `EngineerProblem`, a class cannot be its own
mixin, and duplicates are dropped.

```python
import numpy as np

from enoppy.define import define
from enoppy.engineer import EngineerProblem


class _SphereBase(EngineerProblem):
    """Sum of squares over however many variables the leaf declares."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        return np.array([float(np.sum(x**2))])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        return np.zeros(0)


@define(mixins=(_SphereBase,), name="10-D Sphere", bounds=[(-5.12, 5.12)] * 10, n_cons=0, f_global=0.0)
class TenDSphereProblem(EngineerProblem):
    """No methods of its own; the mixin supplies both."""
```

Any of `bounds` and the counts may instead be a callable taking the class, which
is how one base declares a shape that depends on its subclasses. A callable is
resolved per instantiation, and `strict` calls it once at decoration time to
validate the result:

```python
from typing import ClassVar

from enoppy.define import define
from enoppy.engineer import EngineerProblem


@define(bounds=lambda cls: [(0.0, 90.0)] * cls.DIMS, name="SOPWM inverter")
class _SOPWMInverterProblem(EngineerProblem):
    DIMS: ClassVar[int] = 25
```

A private base (name starting with `_`) may leave `objectives` to its
subclasses; a public class that implements none is rejected at decoration time.

## Further reading

- {doc}`/usage` — the formulation every problem follows, and the penalty.
- {doc}`/api/engineer` — the full `EngineerBase` / `EngineerProblem` API.
