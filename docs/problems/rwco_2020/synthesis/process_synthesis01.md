# Process Synthesis Problem (Case 1)

**Source:** {cite}`kumar-2020`

## Problem Overview

This mixed-integer nonlinear programming benchmark models a small-scale chemical process synthesis problem involving one continuous operating variable and one integer structural decision variable. The objective is to minimize total cost subject to two nonlinear and linear process feasibility constraints.

- **Type:** Single-objective
- **Dimension:** $D = 2$
- **Constraints:** $m = 2$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Continuous process variable | Continuous | $0.0$ | $1.6$ |
| $x_2$ | Integer structural decision variable (rounded internally via round-half-away-from-zero) | Integer | $-0.51$ | $1.49$ |

## Objective Function

Minimize:

$$
f(x) = 2x_1 + x_2
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= 1.25 - x_1^2 - x_2 \le 0 \\
g_2(x) &= x_1 + x_2 - 1.6 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** None; the integer variable $x_2$ is rounded using $\operatorname{sgn}(v)\lfloor |v| + 0.5 \rfloor$ prior to evaluating the objective and constraints.
- **Published optimum:** $f(x^*) = 2.0$ (attained at $(x_1, x_2) = (0.5, 1)$ after rounding).
