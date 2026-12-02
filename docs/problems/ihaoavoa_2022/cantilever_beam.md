# Cantilever Beam Design Problem

**Source:** {cite}`xiao-2022`

## Problem Overview

This problem minimizes the weight of a five-segment hollow square cantilever beam subject to a vertical tip load, where the decision variables represent the cross-sectional widths (or heights) of the five segments.

- **Type:** Single-objective
- **Dimension:** $D = 5$
- **Constraints:** $m = 1$ inequality, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Width/height of segment 1 | Continuous | $0.01$ | $100.0$ |
| $x_2$ | Width/height of segment 2 | Continuous | $0.01$ | $100.0$ |
| $x_3$ | Width/height of segment 3 | Continuous | $0.01$ | $100.0$ |
| $x_4$ | Width/height of segment 4 | Continuous | $0.01$ | $100.0$ |
| $x_5$ | Width/height of segment 5 | Continuous | $0.01$ | $100.0$ |

## Objective Function

Minimize:

$$
f(x) = 0.6224 \sum_{i=1}^{5} x_i
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{61}{x_1^3} + \frac{27}{x_2^3} + \frac{19}{x_3^3} + \frac{7}{x_4^3} + \frac{1}{x_5^3} \le 0
\end{aligned}
$$

*(Note: $g_1(x)$ is implemented as written above without a $-1$ term.)*

## Constants and Published Baseline

- **Parameters:** None.
- **Published optimum:** Not reported in source.
