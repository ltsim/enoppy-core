# Pressure Vessel Design

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem minimizes the total manufacturing cost (material, forming, and welding) of a cylindrical pressure vessel capped at both ends by hemispherical heads, subject to four geometric and volume inequality constraints.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 4$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Shell thickness (integer multiple of $0.0625$) | Discrete | $0.51$ | $99.49$ |
| $x_2$ | Head thickness (integer multiple of $0.0625$) | Discrete | $0.51$ | $99.49$ |
| $x_3$ | Inner radius ($R$) | Continuous | $10.0$ | $200$ |
| $x_4$ | Length of cylindrical section ($L$) | Continuous | $10.0$ | $200$ |

Inside the evaluator, $x_1$ and $x_2$ are rounded to the nearest integer multiple of $0.0625$:

$$
x_1' = \operatorname{round}\!\left(\frac{x_1}{0.0625}\right), \quad x_2' = \operatorname{round}\!\left(\frac{x_2}{0.0625}\right), \quad z_1 = 0.0625 x_1', \quad z_2 = 0.0625 x_2'
$$

## Objective Function

Minimize:

$$
f(x) = 0.6224 z_1 x_3 x_4 + 1.7781 z_2 x_3^2 + 3.1661 z_1^2 x_4 + 19.84 z_1^2 x_3
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= -z_1 + 0.0193 x_3 \le 0 \\
g_2(x) &= -z_2 + 0.00954 x_3 \le 0 \\
g_3(x) &= -\pi x_3^2 x_4 - \frac{4}{3} \pi x_3^3 + 1296000 \le 0 \\
g_4(x) &= x_4 - 240 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Plate thickness step size $= 0.0625$.
- **Published optimum:** $f(x^*) = 5885.3328$
