# Process Design Problem

**Source:** {cite}`kumar-2020`

## Problem Overview

This five-variable mixed-integer quadratic programming benchmark models a chemical process design problem with three continuous operating parameters and two integer equipment-sizing parameters. The objective minimizes a quadratic cost function subject to three bilinear and quadratic inequality constraints.

- **Type:** Single-objective
- **Dimension:** $D = 5$
- **Constraints:** $m = 3$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Continuous process variable | Continuous | $27.0$ | $45.0$ |
| $x_2$ | Continuous process variable | Continuous | $27.0$ | $45.0$ |
| $x_3$ | Continuous process variable | Continuous | $27.0$ | $45.0$ |
| $x_4$ | Integer design variable ($y_1$, rounded internally via round-half-away-from-zero) | Integer | $77.51$ | $102.49$ |
| $x_5$ | Integer design variable ($y_2$, rounded internally via round-half-away-from-zero) | Integer | $32.51$ | $45.49$ |

## Objective Function

Minimize:

$$
f(x) = -5.357854 x_1^2 - 0.835689 x_4 x_3 - 37.29329 x_4 + 40792.141
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= a_0 + a_1 x_5 x_3 + a_2 x_4 x_2 - a_3 x_4^2 x_3 - 92.0 \le 0 \\
g_2(x) &= a_4 + a_5 x_5 x_3 + a_6 x_4 x_2 + a_7 x_1^2 - 110.0 \le 0 \\
g_3(x) &= a_8 + a_9 x_4 x_2 + a_{10} x_4 x_1 + a_{11} x_1 x_2 - 25.0 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Coefficient vector $a = [85.334407, 0.0056858, 0.0006262, 0.0022053, 80.51249, 0.0071317, 0.0029955, 0.0021813, 9.300961, 0.0047026, 0.0012547, 0.0019085]$; integer variables $x_4$ and $x_5$ are rounded using $\operatorname{sgn}(v)\lfloor |v| + 0.5 \rfloor$.
- **Published optimum:** $f(x^*) = 26887.0$ (lies slightly below the box at $x_1 = 17.85$ and is approached from inside the box).
