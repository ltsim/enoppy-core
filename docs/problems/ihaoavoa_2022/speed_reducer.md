# Speed Reducer Design Problem

**Source:** {cite}`xiao-2022`

## Problem Overview

This problem minimizes the weight of a mechanical speed reducer subject to constraints on bending stress of the gear teeth, surface stress, transverse deflections of the shafts, and stresses in the shafts.

- **Type:** Single-objective
- **Dimension:** $D = 7$
- **Constraints:** $m = 11$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Face width | Continuous | $2.6$ | $3.6$ |
| $x_2$ | Module of teeth | Continuous | $0.7$ | $0.8$ |
| $x_3$ | Number of teeth on pinion | Continuous | $17$ | $28$ |
| $x_4$ | Length of first shaft between bearings | Continuous | $7.3$ | $8.3$ |
| $x_5$ | Length of second shaft between bearings | Continuous | $7.8$ | $8.3$ |
| $x_6$ | Diameter of first shaft | Continuous | $2.9$ | $3.9$ |
| $x_7$ | Diameter of second shaft | Continuous | $5.0$ | $5.5$ |

## Objective Function

Minimize:

$$
f(x) = 0.7854 x_1 x_2^2 (3.3333 x_3^2 + 14.9334 x_3 - 43.0934) - 1.508 x_1 (x_6^2 + x_7^2) + 7.4777 (x_6^3 + x_7^3) + 0.7854 (x_4 x_6^2 + x_5 x_7^2)
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{27}{x_1 x_2^2 x_3} - 1 \le 0 \\
g_2(x) &= \frac{397.5}{x_1 x_2^2 x_3^2} - 1 \le 0 \\
g_3(x) &= \frac{1.93 x_4^3}{x_2 x_3 x_6^4} - 1 \le 0 \\
g_4(x) &= \frac{1.93 x_5^3}{x_2 x_3 x_7^4} - 1 \le 0 \\
g_5(x) &= \frac{\sqrt{(745 x_4 / (x_2 x_3))^2 + 16.9 \times 10^6}}{110 x_6^3} - 1 \le 0 \\
g_6(x) &= \frac{\sqrt{(745 x_5 / (x_2 x_3))^2 + 157.5 \times 10^6}}{85 x_7^3} - 1 \le 0 \\
g_7(x) &= \frac{x_2 x_3}{40} - 1 \le 0 \\
g_8(x) &= \frac{5 x_2}{x_1} - 1 \le 0 \\
g_9(x) &= \frac{x_1}{12 x_2} - 1 \le 0 \\
g_{10}(x) &= \frac{1.5 x_6 + 1.9}{x_4} - 1 \le 0 \\
g_{11}(x) &= \frac{1.1 x_7 + 1.9}{x_5} - 1 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** None.
- **Published optimum:** $f(x^*) = 2994.47$ (reported in {cite}`xiao-2022`; note that the paper's printed lower bound $x_5 \ge 7.8$ is stricter than its reported best solution $x_5 = 7.71532$).
- **Formulation notes:** See [Formulation Notes](../../formulations.md#kept-as-published).
