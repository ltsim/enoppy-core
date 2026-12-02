# Livestock Feed Ration - Dairy Cattle (case 1)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem optimizes the daily feed ration composition across 64 feed ingredients for dairy cattle (case 1) to minimize total feed cost while satisfying six nutritional equality balances and a placeholder inequality constraint.

- **Type:** Single-objective
- **Dimension:** $D = 64$
- **Constraints:** $m = 1$ inequality, $p = 6$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{64}$ | Feed ingredient quantities $x_j$ | Continuous | $0.0$ | $10.0$ |

## Objective Function

Minimize:

$$
f(x) = P_1 \cdot x = \sum_{j=1}^{64} P_{1,j} x_j
$$

## Constraints

Let $P \in \mathbb{R}^{14 \times 64}$ denote the dairy feed coefficient matrix (rows $P_1, \dots, P_{14}$), and let $\mathrm{blend} = \sum_{r=2}^{11} P_r$. The single inequality $g_1(x)$ is an all-zero placeholder matching the official problem formulation.

Subject to:

$$
\begin{aligned}
g_1(x) &= 0 \le 0 \\
h_1(x) &= P_{12} \cdot x - 25.67 = 0 \\
h_2(x) &= P_2 \cdot x - 0.0218 = 0 \\
h_3(x) &= P_3 \cdot x - 0.062 = 0 \\
h_4(x) &= P_{13} \cdot x - 0.034 = 0 \\
h_5(x) &= P_{14} \cdot x - 0.021 = 0 \\
h_6(x) &= \mathrm{blend} \cdot x - 0.999 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Dairy feed cost and nutrient coefficient matrix $P \in \mathbb{R}^{14 \times 64}$ from the `FunctionRM_dairy.csv` data table; equality right-hand sides $(25.67, 0.0218, 0.062, 0.034, 0.021, 0.999)$.
- **Published optimum:** $f(x^*) = 6696.4145$
