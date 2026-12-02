# Piston Lever Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A hydraulic piston-actuated lever mechanism is designed to lift a load at a fixed lever angle $\theta = \pi / 4$. The objective is to minimize the volume of hydraulic oil required during the stroke while satisfying force equilibrium, bending moment, stroke-ratio, and geometric clearance constraints.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 4$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Pivot vertical offset $H$ | Continuous | $0.05$ | $500.0$ |
| $x_2$ | Pivot horizontal offset $B$ | Continuous | $0.05$ | $500.0$ |
| $x_3$ | Piston diameter $D$ | Continuous | $0.05$ | $120.0$ |
| $x_4$ | Lever attachment distance $X$ | Continuous | $0.05$ | $500.0$ |

## Objective Function

Let the initial and extended piston lengths be:

$$
L_1 = \sqrt{(x_4 - x_2)^2 + x_1^2}, \qquad L_2 = \sqrt{(x_4 \sin\theta + x_1)^2 + (x_2 - x_4 \cos\theta)^2}
$$

Minimize:

$$
f(x) = 0.25 \pi x_3^2 (L_2 - L_1)
$$

## Constraints

With the moment arm $R$ and piston force $F$ defined as:

$$
R = \frac{|-x_4 (x_4 \sin\theta + x_1) + x_1 (x_2 - x_4 \cos\theta)|}{L_1}, \qquad F = \frac{\pi P x_3^2}{4}
$$

Subject to:

$$
\begin{aligned}
g_1(x) &= Q L \cos\theta - R F \le 0 \\
g_2(x) &= Q (L - x_4) - M_{\max} \le 0 \\
g_3(x) &= 1.2 (L_2 - L_1) - L_1 \le 0 \\
g_4(x) &= \frac{x_3}{2} - x_2 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Lever length $L = 240$, maximum bending moment $M_{\max} = 1.8 \times 10^6$, hydraulic pressure $P = 1500$, external load $Q = 10000$, and lever angle $\theta = \pi / 4$.
- **Published optimum:** Not reported in source.
