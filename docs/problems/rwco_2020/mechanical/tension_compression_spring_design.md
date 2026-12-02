# Tension/Compression Spring Design (Case 1)

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem minimizes the weight of a tension/compression coil spring by choosing its wire diameter, mean coil diameter, and number of active coils, subject to four inequality constraints on minimum deflection, shear stress, surge frequency, and outer diameter limits.

- **Type:** Single-objective
- **Dimension:** $D = 3$
- **Constraints:** $m = 4$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Wire diameter ($d$) | Continuous | $0.05$ | $2.0$ |
| $x_2$ | Mean coil diameter ($D$) | Continuous | $0.25$ | $1.3$ |
| $x_3$ | Number of active coils ($N$) | Continuous | $2.0$ | $15.0$ |

## Objective Function

Minimize:

$$
f(x) = x_1^2 x_2 (x_3 + 2)
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= 1 - \frac{x_2^3 x_3}{71785 x_1^4} \le 0 \\
g_2(x) &= \frac{4 x_2^2 - x_1 x_2}{12566 (x_2 x_1^3 - x_1^4)} + \frac{1}{5108 x_1^2} - 1 \le 0 \\
g_3(x) &= 1 - \frac{140.45 x_1}{x_2^2 x_3} \le 0 \\
g_4(x) &= \frac{x_1 + x_2}{1.5} - 1 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All numeric coefficients are inline in the objective and constraint expressions. Four inequality constraints are evaluated.
- **Published optimum:** $f(x^*) = 0.0127$
