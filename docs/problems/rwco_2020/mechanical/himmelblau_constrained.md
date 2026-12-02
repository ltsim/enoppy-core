# Himmelblau's Function (Constrained)

**Source:** {cite}`kumar-2020`

## Problem Overview

This classical nonlinear benchmark models a five-variable constrained quadratic optimization problem originally formulated by Himmelblau for chemical process and mechanical design. Five continuous decision variables are optimized subject to six two-sided quadratic inequality constraints.

- **Type:** Single-objective
- **Dimension:** $D = 5$
- **Constraints:** $m = 6$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Design variable 1 | Continuous | $78$ | $102$ |
| $x_2$ | Design variable 2 | Continuous | $33$ | $45$ |
| $x_3$ | Design variable 3 | Continuous | $27$ | $45$ |
| $x_4$ | Design variable 4 | Continuous | $27$ | $45$ |
| $x_5$ | Design variable 5 | Continuous | $27$ | $45$ |

## Objective Function

Minimize:

$$
f(x) = 5.3578547 x_3^2 + 0.8356891 x_1 x_5 + 37.293239 x_1 - 40792.141
$$

## Constraints

With intermediate quadratic expressions

$$
\begin{aligned}
G_1 &= 85.334407 + 0.0056858 x_2 x_5 + 0.0006262 x_1 x_4 - 0.0022053 x_3 x_5 \\
G_2 &= 80.51249 + 0.0071317 x_2 x_5 + 0.0029955 x_1 x_2 + 0.0021813 x_3^2 \\
G_3 &= 9.300961 + 0.0047026 x_3 x_5 + 0.0012547 x_1 x_3 + 0.0019085 x_3 x_4
\end{aligned}
$$

subject to:

$$
\begin{aligned}
g_1(x) &= G_1 - 92 \le 0 \\
g_2(x) &= -G_1 \le 0 \\
g_3(x) &= G_2 - 110 \le 0 \\
g_4(x) &= -G_2 + 90 \le 0 \\
g_5(x) &= G_3 - 25 \le 0 \\
g_6(x) &= -G_3 + 20 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All coefficients appear directly in the objective and constraint expressions above.
- **Published optimum:** $f(x^*) = -30665.5387$
