# Tubular Column Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A uniform hollow circular tubular column of fixed height supports an axial compressive load. The objective is to minimize the total material and construction cost subject to compressive yield stress, Euler buckling, and geometric bound constraints.

- **Type:** Single-objective
- **Dimension:** $D = 2$
- **Constraints:** $m = 6$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Mean column diameter $d$ | Continuous | $2.0$ | $14.0$ |
| $x_2$ | Wall thickness $t$ | Continuous | $0.2$ | $0.8$ |

## Objective Function

Minimize:

$$
f(x) = 9.8 x_1 x_2 + 2 x_1
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{P}{\pi x_1 x_2 \sigma_y} - 1 \le 0 \\
g_2(x) &= \frac{8 P L^2}{\pi^3 E x_1 x_2 (x_1^2 + x_2^2)} - 1 \le 0 \\
g_3(x) &= \frac{2.0}{x_1} - 1 \le 0 \\
g_4(x) &= \frac{x_1}{14} - 1 \le 0 \\
g_5(x) &= \frac{0.2}{x_2} - 1 \le 0 \\
g_6(x) &= \frac{x_2}{8} - 1 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Yield stress $\sigma_y = 450$, Young's modulus $E = 0.65 \times 10^6$, compressive load $P = 2300$, and column length $L = 300$.
- **Published optimum:** Not reported in source.
