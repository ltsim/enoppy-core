# Usage

Every problem in enoppy shares the same `EngineerBase` interface. You pick a
problem class (see the [API reference](api/index.md)), instantiate it, and
evaluate candidate solutions.

## 0. The 57 CEC2020 real-world problems

The RWCO 2020 suite is the IEEE CEC2020 competition benchmark: 57 constrained
real-world problems, each reachable by its canonical code.

```python
from enoppy.paper_based.rwco_2020 import RC01, RC34, RC57

problem = RC01()  # Heat Exchanger Network Design (case 1)
print(problem.name)  # official problem name
print(problem.n_dims)  # 9 decision variables
print(problem.n_cons)  # 8 constraints
print(problem.f_global)  # best-known objective value from the paper

x0 = problem.create_solution()
fitness = problem.evaluate(x0)
```

The areas map to these ranges: industrial chemical processes RC01–RC07, process
synthesis and design RC08–RC14, mechanical engineering RC15–RC33, power systems
RC34–RC44, power electronics RC45–RC50, livestock feed ration RC51–RC57. The
classes are grouped into one subpackage per area, with each problem in its own
module named after the class in snake_case, so you can also import the
descriptive name (`BlendingPoolingSeparationProblem`) from the package or from
its area package.

Constraints follow the competition convention: `g(x) <= 0` is feasible, and an
equality `h(x) = 0` is folded into `|h(x)| - 1e-4 <= 0`. Integer variables are
rounded inside the evaluator, exactly like the official MATLAB code, so passing
a continuous vector still gives the black-box value.

## 1. Get a problem and evaluate it

```python
from enoppy.paper_based.moeosma_2023 import SpeedReducerProblem

# SRP = SpeedReducerProblem
# SP = SpringProblem
# HTBP = HydrostaticThrustBearingProblem
# VPP = VibratingPlatformProblem
# CSP = CarSideImpactProblem
# WRMP = WaterResourceManagementProblem
# BCP = BulkCarriersProblem
# MPBPP = MultiProductBatchPlantProblem

srp_prob = SpeedReducerProblem()
print("Lower bound for this problem: ", srp_prob.lb)
print("Upper bound for this problem: ", srp_prob.ub)
x0 = srp_prob.create_solution()
print("Get the objective values of x0: ", srp_prob.objectives(x0))
print("Get the constraint values of x0: ", srp_prob.constraints(x0))
print("Evaluate with default penalty function: ", srp_prob.evaluate(x0))
```

## 2. Design your own penalty function

By default, enoppy combines objectives and constraints with a built-in
penalty. You can plug in your own by passing `f_penalty` to the constructor:

```python
import numpy as np
from enoppy.paper_based.moeosma_2023 import HTBP
# HTBP = HydrostaticThrustBearingProblem


def penalty_func(list_objectives, list_constraints):
    list_constraints[list_constraints < 0] = 0
    return np.sum(list_objectives) + 1e5 * np.sum(list_constraints**2)


htbp_prob = HTBP(f_penalty=penalty_func)
print("Lower bound for this problem: ", htbp_prob.lb)
print("Upper bound for this problem: ", htbp_prob.ub)

x0 = htbp_prob.create_solution()
print("Get the objective values of x0: ", htbp_prob.objectives(x0))
print("Get the constraint values of x0: ", htbp_prob.constraints(x0))
print("Evaluate with default penalty function: ", htbp_prob.evaluate(x0))
```

## Where to go next

* [API reference](api/index.md) — every module, class and method.
* [References](references.md) — the papers behind the problems and citation info.
