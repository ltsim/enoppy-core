# Gear Train Design Problem

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models the gear-ratio matching of a compound gear train. Four decision variables (treated as continuous in the benchmark evaluator without internal rounding) represent the tooth counts of four gears, minimizing the squared deviation from a target transmission ratio of $1/6.931$.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 1$ inequality, $p = 1$ equality

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Gear 1 tooth count ($T_a$) | Continuous | $12.0$ | $60.0$ |
| $x_2$ | Gear 2 tooth count ($T_b$) | Continuous | $12.0$ | $60.0$ |
| $x_3$ | Gear 3 tooth count ($T_d$) | Continuous | $12.0$ | $60.0$ |
| $x_4$ | Gear 4 tooth count ($T_f$) | Continuous | $12.0$ | $60.0$ |

## Objective Function

Minimize:

$$
f(x) = \left(\frac{1}{6.931} - \frac{x_1 x_2}{x_3 x_4}\right)^2
$$

## Constraints

Subject to placeholder zero constraints (always feasible):

$$
\begin{aligned}
g_1(x) &= 0 \le 0 \\
h_1(x) &= 0 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Target gear ratio $1/6.931$.
- **Published optimum:** $f(x^*) = 0.0000$
