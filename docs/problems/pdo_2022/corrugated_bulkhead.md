# Corrugated Bulkhead Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A corrugated ship bulkhead is sized by its corrugation width, depth, length, and plate thickness. The objective is to minimize the structural weight of the bulkhead subject to section modulus, moment of inertia, local buckling, minimum thickness, and geometric ordering constraints.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 6$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Corrugation width | Continuous | $0.0$ | $100.0$ |
| $x_2$ | Corrugation depth | Continuous | $0.0$ | $100.0$ |
| $x_3$ | Corrugation length | Continuous | $0.0$ | $100.0$ |
| $x_4$ | Plate thickness | Continuous | $0.0$ | $5.0$ |

## Objective Function

Minimize:

$$
f(x) = \frac{5.885 x_4 (x_1 + x_3)}{x_1 + \sqrt{|x_3^2 - x_2^2|}}
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= -x_4 x_3 \left(0.4 x_1 + \frac{x_3}{6}\right) + 8.94 \left(x_1 + \sqrt{|x_3^2 - x_2^2|}\right) \le 0 \\
g_2(x) &= -x_4 x_2^2 \left(0.2 x_1 + \frac{x_3}{12}\right) + 2.2 \left(8.94 \left(x_1 + \sqrt{|x_3^2 - x_2^2|}\right)\right)^{4/3} \le 0 \\
g_3(x) &= -x_4 + 0.0156 x_1 + 0.15 \le 0 \\
g_4(x) &= -x_4 + 0.0156 x_3 + 0.15 \le 0 \\
g_5(x) &= -x_4 + 1.05 \le 0 \\
g_6(x) &= -x_3 + x_2 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All structural and material constants are embedded in the objective and constraint coefficients.
- **Published optimum:** Not reported in source.
