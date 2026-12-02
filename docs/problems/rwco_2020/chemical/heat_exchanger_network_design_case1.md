# Heat Exchanger Network Design (Case 1)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models the optimal design of a heat exchanger network (Case 1) involving heat duties, heat-transfer area parameters, and stream temperatures. The objective is to minimize the total capital cost of the heat exchangers subject to energy balances and logarithmic mean temperature difference relations.

- **Type:** Single-objective
- **Dimension:** $D = 9$
- **Constraints:** $m = 0$ inequalities, $p = 8$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Heat exchanger 1 area / sizing variable | Continuous | $0.0$ | $10.0$ |
| $x_2$ | Heat exchanger 2 area / sizing variable | Continuous | $0.0$ | $200.0$ |
| $x_3$ | Heat duty of exchanger 1 | Continuous | $0.0$ | $100.0$ |
| $x_4$ | Flow / capacity parameter for exchanger 1 | Continuous | $0.0$ | $200.0$ |
| $x_5$ | Heat duty of exchanger 2 | Continuous | $1000.0$ | $2000000.0$ |
| $x_6$ | Flow / capacity parameter for exchanger 2 | Continuous | $0.0$ | $600.0$ |
| $x_7$ | Intermediate stream temperature 1 | Continuous | $100.0$ | $600.0$ |
| $x_8$ | Intermediate stream temperature 2 | Continuous | $100.0$ | $600.0$ |
| $x_9$ | Intermediate stream temperature 3 | Continuous | $100.0$ | $900.0$ |

## Objective Function

Minimize:

$$
f(x) = 35 x_1^{0.6} + 35 x_2^{0.6}
$$

## Constraints

Subject to:

$$
\begin{aligned}
h_1(x) &= 200 x_1 x_4 - x_3 = 0 \\
h_2(x) &= 200 x_2 x_6 - x_5 = 0 \\
h_3(x) &= x_3 - 10000 (x_7 - 100) = 0 \\
h_4(x) &= x_5 - 10000 (300 - x_7) = 0 \\
h_5(x) &= x_3 - 10000 (600 - x_8) = 0 \\
h_6(x) &= x_5 - 10000 (900 - x_9) = 0 \\
h_7(x) &= x_4 \ln\left(|x_8 - 100| + 10^{-8}\right) - x_4 \ln\left((600 - x_7) + 10^{-8}\right) - x_8 + x_7 + 500 = 0 \\
h_8(x) &= x_6 \ln\left(|x_9 - x_7| + 10^{-8}\right) - x_6 \ln(600) - x_9 + x_7 + 600 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All coefficients appear inline in the objective and constraint equations; equality constraints are folded as $|h_k(x)| - \varepsilon \le 0$ with $\varepsilon = 10^{-4}$.
- **Published optimum:** $f(x^*) = 189.3116$
