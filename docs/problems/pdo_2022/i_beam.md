# I Beam Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A structural I-beam cross section is parameterized by its flange width, total height, web thickness, and flange thickness. The objective is to minimize the vertical deflection of the beam subject to cross-sectional area and combined bending stress constraints.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 2$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Flange width $b$ | Continuous | $10.0$ | $50.0$ |
| $x_2$ | Total beam height $h$ | Continuous | $10.0$ | $80.0$ |
| $x_3$ | Web thickness $t_w$ | Continuous | $0.9$ | $5.0$ |
| $x_4$ | Flange thickness $t_f$ | Continuous | $0.9$ | $5.0$ |

## Objective Function

Minimize:

$$
f(x) = \frac{500.0}{\frac{x_3 (x_2 - 2 x_4)^3}{12} + \frac{x_1 x_4^3}{6} + 2 x_1 x_4 (x_2 - x_4)^2}
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= 2 x_1 x_3 + x_3 (x_2 - 2 x_4) - 300 \le 0 \\
g_2(x) &= \frac{18 \times 10^4 x_2}{x_3 (x_2 - 2 x_4)^3 + 2 x_1 x_3 (4 x_4^2 + 3 x_2 (x_2 - 2 x_4))} + \frac{15 \times 10^3 x_1}{(x_2 - 2 x_4) x_3^2 + 2 x_3 x_1^3} - 56 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Maximum cross-sectional area $300$; maximum allowable stress $56$.
- **Published optimum:** Not reported in source.
