# Speed Reducer Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A single-stage helical gearbox speed reducer for a light-airplane engine is parameterized by seven geometric dimensions, including an integer pinion tooth count. The objective is to minimize the total weight of the gear and shafts subject to eleven constraints covering bending stress, surface stress, shaft deflections, and shaft stresses.

- **Type:** Single-objective
- **Dimension:** $D = 7$
- **Constraints:** $m = 11$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Face width $b$ | Continuous | $2.6$ | $3.6$ |
| $x_2$ | Module of teeth $m$ | Continuous | $0.7$ | $0.8$ |
| $x_3$ | Number of teeth on pinion $z$ | Integer | $17$ | $28$ |
| $x_4$ | Length of shaft 1 between bearings $l_1$ | Continuous | $7.3$ | $8.3$ |
| $x_5$ | Length of shaft 2 between bearings $l_2$ | Continuous | $7.3$ | $8.3$ |
| $x_6$ | Diameter of shaft 1 ($d_1$) | Continuous | $2.9$ | $3.9$ |
| $x_7$ | Diameter of shaft 2 ($d_2$) | Continuous | $5.0$ | $5.5$ |

Continuous values of $x_3$ in $[17, 28.99]$ are truncated to integers in $\{17, \dots, 28\}$ before evaluation.

## Objective Function

Minimize:

$$
f(x) = 0.7854 x_1 x_2^2 (3.3333 x_3^2 + 14.9334 x_3 - 43.0934) - 1.508 x_1 (x_6^2 + x_7^2) + 7.4777 (x_6^3 + x_7^3) + 0.7854 (x_4 x_6^2 + x_5 x_7^2)
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{27.0}{x_1 x_2^2 x_3} - 1 \le 0 \\
g_2(x) &= \frac{397.5}{x_1 x_2^2 x_3^2} - 1 \le 0 \\
g_3(x) &= \frac{1.93 x_4^2}{x_2 x_6^4 x_3} - 1 \le 0 \\
g_4(x) &= \frac{1.93 x_5^2}{x_2 x_7^4 x_3} - 1 \le 0 \\
g_5(x) &= \frac{\sqrt{(745 x_4 / (x_2 x_3))^2 + 16 \times 10^6}}{110 x_6^3} - 1 \le 0 \\
g_6(x) &= \frac{\sqrt{(745 x_5 / (x_2 x_3))^2 + 157.5 \times 10^6}}{85 x_7^3} - 1 \le 0 \\
g_7(x) &= \frac{x_2 x_3}{40} - 1 \le 0 \\
g_8(x) &= \frac{5 x_2}{x_1} - 1 \le 0 \\
g_9(x) &= \frac{x_1}{12.0 x_2} - 1 \le 0 \\
g_{10}(x) &= \frac{1.5 x_6 + 1.9}{x_4} - 1 \le 0 \\
g_{11}(x) &= \frac{1.1 x_7 + 1.9}{x_5} - 1 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All material and gear-rating constants are embedded in the objective and constraint coefficients.
- **Published optimum:** Not reported in source.
- **Formulation notes:** See [Formulation Notes](../../formulations.md#changes-made).
