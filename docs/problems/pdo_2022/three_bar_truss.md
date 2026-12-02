# Three Bar Truss Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A symmetric planar three-bar truss structure supports a vertical point load at its common joint. The objective is to minimize the total volume of the truss bars subject to allowable axial stress constraints in each member.

- **Type:** Single-objective
- **Dimension:** $D = 2$
- **Constraints:** $m = 3$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Cross-sectional area of outer bars 1 and 3 | Continuous | $0.0$ | $1.0$ |
| $x_2$ | Cross-sectional area of central bar 2 | Continuous | $0.0$ | $1.0$ |

## Objective Function

Minimize:

$$
f(x) = (2\sqrt{2} x_1 + x_2) L
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{\sqrt{2} x_1 + x_2}{\sqrt{2} x_1^2 + 2 x_1 x_2} P - \sigma \le 0 \\
g_2(x) &= \frac{x_2 P}{\sqrt{x_1^2 + 2 x_1 x_2}} - \sigma \le 0 \\
g_3(x) &= \frac{P}{\sqrt{2} x_2 + x_1} - \sigma \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Reference bar length $L = 100$, applied load $P = 2$, and allowable stress $\sigma = 2$.
- **Published optimum:** Not reported in source.
