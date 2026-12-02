# Compression Spring Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A helical tension/compression coil spring is designed to carry a specified axial load. The objective is to minimize the spring weight subject to constraints on minimum deflection, shear stress, surge frequency, and outer diameter.

- **Type:** Single-objective
- **Dimension:** $D = 3$
- **Constraints:** $m = 4$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Wire diameter $d$ | Continuous | $0.05$ | $2.0$ |
| $x_2$ | Mean coil diameter $D$ | Continuous | $0.25$ | $1.3$ |
| $x_3$ | Number of active coils $P$ | Continuous | $2.0$ | $15.0$ |

## Objective Function

Minimize:

$$
f(x) = (x_3 + 2) x_2 x_1^2
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= 1 - \frac{x_2^3 x_3}{71785 x_1^4} \le 0 \\
g_2(x) &= \frac{4 x_2^2 - x_1 x_2}{12566 (x_3 x_1^3 - x_1^4)} + \frac{1.0}{5108 x_1^2} - 1 \le 0 \\
g_3(x) &= 1 - \frac{140.45 x_1}{x_2^2 x_3} \le 0 \\
g_4(x) &= \frac{x_1 + x_2}{1.5} - 1 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All physical constants are embedded in the objective and constraint coefficients.
- **Published optimum:** Not reported in source.
