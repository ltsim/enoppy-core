# Reactor Network Design

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models the design of a sequence of two continuous stirred-tank reactors carrying out consecutive first-order reactions. The goal is to maximize the concentration of the desired intermediate product (formulated as minimizing $-x_4$) subject to steady-state species mass balances and a total reactor residence-time bound.

- **Type:** Single-objective
- **Dimension:** $D = 6$
- **Constraints:** $m = 1$ inequality, $p = 4$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Outlet concentration of species A in reactor 1 | Continuous | $0.0$ | $1.0$ |
| $x_2$ | Outlet concentration of species A in reactor 2 | Continuous | $0.0$ | $1.0$ |
| $x_3$ | Outlet concentration of species B in reactor 1 | Continuous | $0.0$ | $1.0$ |
| $x_4$ | Outlet concentration of species B in reactor 2 | Continuous | $0.0$ | $1.0$ |
| $x_5$ | Residence time / volume parameter of reactor 1 | Continuous | $10^{-5}$ | $16.0$ |
| $x_6$ | Residence time / volume parameter of reactor 2 | Continuous | $10^{-5}$ | $16.0$ |

## Objective Function

Minimize:

$$
f(x) = -x_4
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \sqrt{x_5} + \sqrt{x_6} - 4.0 \le 0 \\
h_1(x) &= x_1 + K_1 x_2 x_5 - 1.0 = 0 \\
h_2(x) &= x_2 - x_1 + K_2 x_2 x_6 = 0 \\
h_3(x) &= x_3 + x_1 + K_3 x_3 x_5 - 1.0 = 0 \\
h_4(x) &= x_4 - x_3 + x_2 - x_1 + K_4 x_4 x_6 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** First-order reaction rate constants:
  - $K_1 = 0.09755988$
  - $K_2 = 0.99 \times 0.09755988 = 0.0965842812$
  - $K_3 = 0.0391908$
  - $K_4 = 0.9 \times 0.0391908 = 0.03527172$
  - Equality constraints are folded as $|h_k(x)| - \varepsilon \le 0$ with $\varepsilon = 10^{-4}$.
- **Published optimum:** $f(x^*) = -0.3883$
