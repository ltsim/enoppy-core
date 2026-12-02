# Haverly's Pooling Problem

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

Haverly's pooling problem is a classic bilinear process-synthesis benchmark in which three raw-material streams of differing sulfur contents are blended through an intermediate pool and directly into two final products. The objective is to maximize net profit (minimizing negative profit) while satisfying component mass balances and product sulfur specifications.

- **Type:** Single-objective
- **Dimension:** $D = 9$
- **Constraints:** $m = 2$ inequalities, $p = 4$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Flow rate of product 1 | Continuous | $0.0$ | $100.0$ |
| $x_2$ | Flow rate of product 2 | Continuous | $0.0$ | $200.0$ |
| $x_3$ | Flow rate of raw material A into pool | Continuous | $0.0$ | $100.0$ |
| $x_4$ | Flow rate of raw material B into pool | Continuous | $0.0$ | $100.0$ |
| $x_5$ | Direct flow rate of raw material C to product 1 | Continuous | $0.0$ | $100.0$ |
| $x_6$ | Direct flow rate of raw material C to product 2 | Continuous | $0.0$ | $100.0$ |
| $x_7$ | Flow rate from pool to product 1 | Continuous | $0.0$ | $200.0$ |
| $x_8$ | Flow rate from pool to product 2 | Continuous | $0.0$ | $100.0$ |
| $x_9$ | Sulfur quality of the intermediate pool | Continuous | $0.0$ | $200.0$ |

## Objective Function

Minimize:

$$
f(x) = -\big(9.0 x_1 + 15.0 x_2 - 6.0 x_3 - 16.0 x_4 - 10.0 (x_5 + x_6)\big)
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= x_9 x_7 + 2.0 x_5 - 2.5 x_1 \le 0 \\
g_2(x) &= x_9 x_8 + 2.0 x_6 - 1.5 x_2 \le 0 \\
h_1(x) &= x_7 + x_8 - x_3 - x_4 = 0 \\
h_2(x) &= x_1 - x_7 - x_5 = 0 \\
h_3(x) &= x_2 - x_8 - x_6 = 0 \\
h_4(x) &= x_9 x_7 + x_9 x_8 - 3.0 x_3 - x_4 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Unit prices, costs, and sulfur contents appear inline in the objective and constraints; equality constraints are folded as $|h_k(x)| - \varepsilon \le 0$ with $\varepsilon = 10^{-4}$.
- **Published optimum:** $f(x^*) = -400.0056$
