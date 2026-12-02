# Process Synthesis and Design Problem

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This mixed-integer nonlinear programming problem couples process synthesis and design by selecting one integer structural variable alongside two continuous operating variables. The goal is to minimize a linear cost objective while satisfying one linear inequality and one nonlinear equality relation.

- **Type:** Single-objective
- **Dimension:** $D = 3$
- **Constraints:** $m = 1$ inequality, $p = 1$ equality

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Continuous process variable | Continuous | $0.5$ | $1.4$ |
| $x_2$ | Continuous design variable | Continuous | $0.5$ | $1.4$ |
| $x_3$ | Integer synthesis variable (rounded internally via round-half-away-from-zero for objective and inequality) | Integer | $-0.51$ | $1.49$ |

## Objective Function

Minimize:

$$
f(x) = -x_3 + 2x_1 + x_2
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= -x_1 + x_2 + x_3 \le 0 \\
h_1(x) &= x_1 - 2\exp(-x_2) = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Equality tolerance $\varepsilon = 10^{-4}$ (equality constraint folded as $|h_1(x)| - \varepsilon \le 0$); $x_3$ is rounded using $\operatorname{sgn}(v)\lfloor |v| + 0.5 \rfloor$.
- **Published optimum:** $f(x^*) = 2.5577$.
