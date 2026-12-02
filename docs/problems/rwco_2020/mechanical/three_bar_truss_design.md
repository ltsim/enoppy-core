# Three-Bar Truss Design

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem minimizes the volume of a statically loaded three-bar planar truss by adjusting the cross-sectional areas of its symmetric outer and central members, subject to three stress inequality constraints.

- **Type:** Single-objective
- **Dimension:** $D = 2$
- **Constraints:** $m = 3$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Cross-sectional area of outer bars | Continuous | $0.0$ | $1.0$ |
| $x_2$ | Cross-sectional area of central bar | Continuous | $0.0$ | $1.0$ |

## Objective Function

Minimize:

$$
f(x) = 100 (2 \sqrt{2} x_1 + x_2)
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{\sqrt{2} x_1 + x_2}{\sqrt{2} x_1^2 + 2 x_1 x_2} P - \sigma \le 0 \\
g_2(x) &= \frac{x_2}{\sqrt{2} x_1^2 + 2 x_1 x_2} P - \sigma \le 0 \\
g_3(x) &= \frac{1}{\sqrt{2} x_2 + x_1} P - \sigma \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Applied load $P = 2$, allowable stress $\sigma = 2$.
- **Published optimum:** $f(x^*) = 263.8958$
