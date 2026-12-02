# Reinforced Concreate Beam Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A simply supported reinforced concrete beam is designed to carry a specified bending moment. The objective is to minimize the total material cost of concrete and reinforcing steel subject to aspect-ratio and flexural strength constraints.

- **Type:** Single-objective
- **Dimension:** $D = 3$
- **Constraints:** $m = 2$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Reinforcing steel area index (mapped to $A_s$) | Discrete | $0.0$ | $10.99$ |
| $x_2$ | Beam width $b$ | Integer | $28.0$ | $40.99$ |
| $x_3$ | Beam depth $h$ | Continuous | $5.0$ | $10.0$ |

Before evaluation, continuous values of $x_1$ are floored to an index $k = \lfloor x_1 \rfloor \in \{0, \dots, 10\}$ and mapped to the discrete steel area $A_s \in \{6.0, 6.16, 6.32, 6.6, 7.0, 7.11, 7.2, 7.8, 7.9, 8.0, 8.4\}$, while $x_2$ is truncated to an integer $b \in \{28, \dots, 40\}$.

## Objective Function

Using the decoded variables $x_1 = A_s$, $x_2 = b$, and $x_3 = h$, minimize:

$$
f(x) = 29.4 x_1 + 0.6 x_2 x_3
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{x_2}{x_3} - 4 \le 0 \\
g_2(x) &= 180 + \frac{7.375 x_1^2}{x_3} - x_1 x_2 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Discrete reinforcing steel area set $\{6.0, 6.16, 6.32, 6.6, 7.0, 7.11, 7.2, 7.8, 7.9, 8.0, 8.4\}$.
- **Published optimum:** $f(x^*) = 359.208$ at $A_s = 6.32$ (index $2$), $b = 34$, $h = 8.5$.
- **Formulation notes:** See [Formulation Notes](../../formulations.md#changes-made).
