# Cantilever Beam Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A stepped cantilever beam composed of five hollow square-cross-section segments is loaded at its free end. The objective is to minimize the total weight of the beam while satisfying a vertical tip-deflection constraint.

- **Type:** Single-objective
- **Dimension:** $D = 5$
- **Constraints:** $m = 1$ inequality, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Height (width) of segment 1 | Continuous | $0.01$ | $100.0$ |
| $x_2$ | Height (width) of segment 2 | Continuous | $0.01$ | $100.0$ |
| $x_3$ | Height (width) of segment 3 | Continuous | $0.01$ | $100.0$ |
| $x_4$ | Height (width) of segment 4 | Continuous | $0.01$ | $100.0$ |
| $x_5$ | Height (width) of segment 5 | Continuous | $0.01$ | $100.0$ |

## Objective Function

Minimize:

$$
f(x) = 0.0624 \sum_{i=1}^{5} x_i
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{61.0}{x_1^3} + \frac{37.0}{x_2^3} + \frac{19.0}{x_3^3} + \frac{7.0}{x_4^3} + \frac{1.0}{x_5^3} - 1 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Weight coefficient $0.0624$; deflection coefficients $(61.0, 37.0, 19.0, 7.0, 1.0)$.
- **Published optimum:** Not reported in source.
