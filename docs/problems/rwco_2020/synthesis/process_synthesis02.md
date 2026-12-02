# Process Synthesis Problem (Case 2)

**Source:** {cite}`kumar-2020`

## Problem Overview

This seven-variable mixed-integer nonlinear programming benchmark represents a multi-unit chemical process synthesis network with three continuous stream variables and four binary unit-existence variables. The objective minimizes a nonlinear synthesis cost function subject to nine linear and quadratic structural constraints.

- **Type:** Single-objective
- **Dimension:** $D = 7$
- **Constraints:** $m = 9$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Continuous process variable | Continuous | $0.0$ | $100.0$ |
| $x_2$ | Continuous process variable | Continuous | $0.0$ | $100.0$ |
| $x_3$ | Continuous process variable | Continuous | $0.0$ | $100.0$ |
| $x_4$ | Binary unit-selection variable ($y_1$, rounded internally via round-half-away-from-zero) | Integer | $-0.51$ | $1.49$ |
| $x_5$ | Binary unit-selection variable ($y_2$, rounded internally via round-half-away-from-zero) | Integer | $-0.51$ | $1.49$ |
| $x_6$ | Binary unit-selection variable ($y_3$, rounded internally via round-half-away-from-zero) | Integer | $-0.51$ | $1.49$ |
| $x_7$ | Binary unit-selection variable ($y_4$, rounded internally via round-half-away-from-zero) | Integer | $-0.51$ | $1.49$ |

## Objective Function

Minimize:

$$
f(x) = (x_4 - 1)^2 + (x_5 - 1)^2 + (x_6 - 1)^2 - \ln(x_7 + 1) + (x_1 - 1)^{22} + (x_2 - 2)^2 + (x_3 - 3)^2
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= x_1 + x_2 + x_3 + x_4 + x_5 + x_6 - 5.0 \le 0 \\
g_2(x) &= x_6^2 + x_1^2 + x_2^2 + x_3^2 - 5.5 \le 0 \\
g_3(x) &= x_1 + x_4 - 1.2 \le 0 \\
g_4(x) &= x_2 + x_5 - 1.8 \le 0 \\
g_5(x) &= x_3 + x_6 - 2.5 \le 0 \\
g_6(x) &= x_1 + x_7 - 1.2 \le 0 \\
g_7(x) &= x_5^2 + x_2^2 - 1.64 \le 0 \\
g_8(x) &= x_6^2 + x_3^2 - 4.25 \le 0 \\
g_9(x) &= x_5^2 + x_3^2 - 4.64 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** None; the binary variables $x_4, x_5, x_6, x_7$ are rounded using $\operatorname{sgn}(v)\lfloor |v| + 0.5 \rfloor$. The exponent $22$ on $(x_1 - 1)^{22}$ follows the official competition formulation verbatim.
- **Published optimum:** $f(x^*) = 2.9248$.
