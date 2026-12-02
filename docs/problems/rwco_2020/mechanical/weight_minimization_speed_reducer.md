# Weight Minimization of a Speed Reducer

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem minimizes the total weight of a speed reducer subject to eleven mechanical design constraints covering gear-tooth bending stress, surface stress, transverse shaft deflections, and shaft stresses.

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
| $x_5$ | Length of second shaft between bearings | Continuous | $7.3$ | $8.3$ |
| $x_6$ | Diameter of first shaft | Continuous | $2.9$ | $3.9$ |
| $x_7$ | Diameter of second shaft | Continuous | $5$ | $5.5$ |

## Objective Function

Minimize:

$$
f(x) = 0.7854 x_1 x_2^2 (3.3333 x_3^2 + 14.9334 x_3 - 43.0934) - 1.508 x_1 (x_6^2 + x_7^2) + 7.477 (x_6^3 + x_7^3) + 0.7854 (x_4 x_6^2 + x_5 x_7^2)
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= -x_1 x_2^2 x_3 + 27 \le 0 \\
g_2(x) &= -x_1 x_2^2 x_3^2 + 397.5 \le 0 \\
g_3(x) &= -x_2 x_6^4 x_3 x_4^{-3} + 1.93 \le 0 \\
g_4(x) &= -\frac{x_2 x_7^4 x_3}{x_5^3} + 1.93 \le 0 \\
g_5(x) &= 10 x_6^{-3} \sqrt{16.91 \times 10^6 + \left(\frac{745 x_4}{x_2 x_3}\right)^2} - 1100 \le 0 \\
g_6(x) &= 10 x_7^{-3} \sqrt{157.5 \times 10^6 + \left(\frac{745 x_5}{x_2 x_3}\right)^2} - 850 \le 0 \\
g_7(x) &= x_2 x_3 - 40 \le 0 \\
g_8(x) &= -\frac{x_1}{x_2} + 5 \le 0 \\
g_9(x) &= \frac{x_1}{x_2} - 12 \le 0 \\
g_{10}(x) &= 1.5 x_6 - x_4 + 1.9 \le 0 \\
g_{11}(x) &= 1.1 x_7 - x_5 + 1.9 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All numeric coefficients are inline in the objective and constraint expressions.
- **Published optimum:** $f(x^*) = 2994.4245$
