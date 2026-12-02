# Speed Reducer Design Problem

**Source:** {cite}`luo-2023`

## Problem Overview

This problem models the design of a gearbox speed reducer between an engine and a propeller. The goal is to simultaneously minimize total gearbox weight and the bending stress on shaft 1 subject to gear tooth stress, shaft deflection, dimensional, and stress limits.

- **Type:** Multi-objective ($M = 2$)
- **Dimension:** $D = 7$
- **Constraints:** $m = 11$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

The pinion tooth count $x_3$ is truncated to an integer ($\lfloor x_3 \rfloor$) when amending candidate solutions.

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | $b$, face width | Continuous | $2.6$ | $3.6$ |
| $x_2$ | $m$, module of teeth | Continuous | $0.7$ | $0.8$ |
| $x_3$ | $z$, number of teeth on pinion | Integer | $17$ | $28$ |
| $x_4$ | $l_1$, length of shaft 1 between bearings | Continuous | $7.3$ | $8.3$ |
| $x_5$ | $l_2$, length of shaft 2 between bearings | Continuous | $7.3$ | $8.3$ |
| $x_6$ | $d_1$, diameter of shaft 1 | Continuous | $2.9$ | $3.9$ |
| $x_7$ | $d_2$, diameter of shaft 2 | Continuous | $5.0$ | $5.5$ |

## Objective Functions

Minimize:

$$
\begin{aligned}
f_1(x) &= 0.7854 x_1 x_2^2 \left(14.9334 x_3 + 3.3333 x_3^2 - 43.0934\right) - 1.508 x_1 \left(x_6^2 + x_7^2\right) \\
       &\quad + 0.7854 \left(x_4 x_6^2 + x_5 x_7^2\right) + 7.4777 \left(x_6^3 + x_7^3\right) \\
f_2(x) &= \frac{\sqrt{\left(\frac{745 x_4}{x_2 x_3}\right)^2 + 16.9 \times 10^6}}{0.1 x_6^3}
\end{aligned}
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{27}{x_1 x_3 x_2^2} - 1 \le 0 \\
g_2(x) &= \frac{397.5}{x_1 x_2^2 x_3^2} - 1 \le 0 \\
g_3(x) &= \frac{1.93 x_4^3}{x_2 x_3 x_6^4} - 1 \le 0 \\
g_4(x) &= \frac{1.93 x_5^3}{x_2 x_3 x_7^4} - 1 \le 0 \\
g_5(x) &= \frac{x_2 x_3}{40} - 1 \le 0 \\
g_6(x) &= \frac{x_1}{12 x_2} - 1 \le 0 \\
g_7(x) &= \frac{5 x_2}{x_1} - 1 \le 0 \\
g_8(x) &= \frac{1.5 x_6 + 1.9}{x_4} - 1 \le 0 \\
g_9(x) &= \frac{1.1 x_7 + 1.9}{x_5} - 1 \le 0 \\
g_{10}(x) &= \frac{\sqrt{\left(\frac{745 x_4}{x_2 x_3}\right)^2 + 16.9 \times 10^6}}{0.1 x_6^3} - 1100 \le 0 \\
g_{11}(x) &= \frac{\sqrt{\left(\frac{745 x_5}{x_2 x_3}\right)^2 + 157.5 \times 10^6}}{0.1 x_7^3} - 850 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All mechanical constants and coefficients are inline in the objective and constraint expressions above.
- **Published optimum:** Not reported in source.
- **Formulation notes:** The authors' code rounds the tooth count with bounds $[16.51, 28.49]$, whereas this formulation truncates $x_3$ on $[17, 28]$. See [Formulation Notes](../../formulations.md#open-discrepancies).
