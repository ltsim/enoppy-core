# Process Flow Sheeting Problem

**Source:** {cite}`kumar-2020`

## Problem Overview

This benchmark models a chemical process flow-sheeting problem with two continuous operating variables and one binary/integer unit-selection variable. The objective is to minimize a quadratic-linear cost function subject to three nonlinear and linear process constraints.

- **Type:** Single-objective
- **Dimension:** $D = 3$
- **Constraints:** $m = 3$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Continuous process variable | Continuous | $0.2$ | $1.0$ |
| $x_2$ | Continuous process variable | Continuous | $-2.22554$ | $-1.0$ |
| $x_3$ | Integer flow-sheet decision variable (rounded internally via round-half-away-from-zero) | Integer | $-0.51$ | $1.49$ |

## Objective Function

Minimize:

$$
f(x) = -0.7x_3 + 5(x_1 - 0.5)^2 + 0.8
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= -\exp(x_1 - 0.2) - x_2 \le 0 \\
g_2(x) &= x_2 + 1.1x_3 + 1.0 \le 0 \\
g_3(x) &= x_1 - x_3 - 0.2 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** None; the integer variable $x_3$ is rounded using $\operatorname{sgn}(v)\lfloor |v| + 0.5 \rfloor$ prior to evaluating the objective and constraints.
- **Published optimum:** $f(x^*) = 1.0765$.
