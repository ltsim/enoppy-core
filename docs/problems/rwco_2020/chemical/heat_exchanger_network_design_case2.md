# Heat Exchanger Network Design (Case 2)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models the optimal design of a three-exchanger heat exchanger network (Case 2) involving heat loads, overall heat-transfer coefficients / capacity ratios, and stream temperatures. The goal is to minimize total heat-transfer area cost while satisfying energy balances and logarithmic mean temperature difference constraints.

- **Type:** Single-objective
- **Dimension:** $D = 11$
- **Constraints:** $m = 0$ inequalities, $p = 9$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Heat duty of exchanger 1 | Continuous | $10^4$ | $8.19 \times 10^5$ |
| $x_2$ | Heat duty of exchanger 2 | Continuous | $10^4$ | $1.131 \times 10^6$ |
| $x_3$ | Heat duty of exchanger 3 | Continuous | $10^4$ | $2.05 \times 10^6$ |
| $x_4$ | Temperature-difference / capacity parameter 1 | Continuous | $0.0$ | $0.05074$ |
| $x_5$ | Temperature-difference / capacity parameter 2 | Continuous | $0.0$ | $0.05074$ |
| $x_6$ | Temperature-difference / capacity parameter 3 | Continuous | $0.0$ | $0.05074$ |
| $x_7$ | Stream temperature 1 | Continuous | $100.0$ | $200.0$ |
| $x_8$ | Stream temperature 2 | Continuous | $100.0$ | $300.0$ |
| $x_9$ | Stream temperature 3 | Continuous | $100.0$ | $300.0$ |
| $x_{10}$ | Stream temperature 4 | Continuous | $100.0$ | $300.0$ |
| $x_{11}$ | Stream temperature 5 | Continuous | $100.0$ | $400.0$ |

## Objective Function

Minimize:

$$
f(x) = \left(\frac{x_1}{120 x_4}\right)^{0.6} + \left(\frac{x_2}{80 x_5}\right)^{0.6} + \left(\frac{x_3}{40 x_6}\right)^{0.6}
$$

## Constraints

Subject to:

$$
\begin{aligned}
h_1(x) &= x_1 - 10^4 (x_7 - 100) = 0 \\
h_2(x) &= x_2 - 10^4 (x_8 - x_7) = 0 \\
h_3(x) &= x_3 - 10^4 (500 - x_8) = 0 \\
h_4(x) &= x_1 - 10^4 (300 - x_9) = 0 \\
h_5(x) &= x_2 - 10^4 (400 - x_{10}) = 0 \\
h_6(x) &= x_3 - 10^4 (600 - x_{11}) = 0 \\
h_7(x) &= x_4 \ln\left(|x_9 - 100| + 10^{-8}\right) - x_4 \ln\left(300 - x_7 + 10^{-8}\right) - x_9 - x_7 + 400 = 0 \\
h_8(x) &= x_5 \ln\left(|x_{10} - x_7| + 10^{-8}\right) - x_5 \ln\left(|400 - x_8| + 10^{-8}\right) - x_{10} + x_7 - x_8 + 400 = 0 \\
h_9(x) &= x_6 \ln\left(|x_{11} - x_8| + 10^{-8}\right) - x_6 \ln(100) - x_{11} + x_8 + 100 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All coefficients appear inline in the objective and constraint equations; equality constraints are folded as $|h_k(x)| - \varepsilon \le 0$ with $\varepsilon = 10^{-4}$. Note that the objective is undefined when $x_4 = 0$, $x_5 = 0$, or $x_6 = 0$.
- **Published optimum:** $f(x^*) = 7049.0370$
