# Two-Reactor Problem

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models the optimal selection and sizing of two alternative chemical reactors in a process network. Five continuous flow and reactor-volume variables and two binary selection variables are optimized to minimize total capital and operating cost subject to capacity limits and material-balance equalities.

- **Type:** Single-objective
- **Dimension:** $D = 7$
- **Constraints:** $m = 4$ inequalities, $p = 4$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Feed flow rate to reactor 1 | Continuous | $0.0$ | $20.0$ |
| $x_2$ | Feed flow rate to reactor 2 | Continuous | $0.0$ | $20.0$ |
| $x_3$ | Volume of reactor 1 ($v_1$) | Continuous | $0.0$ | $10.0$ |
| $x_4$ | Volume of reactor 2 ($v_2$) | Continuous | $0.0$ | $10.0$ |
| $x_5$ | Binary selection variable for reactor 1 ($y_1$, rounded internally via round-half-away-from-zero) | Integer | $-0.51$ | $1.49$ |
| $x_6$ | Binary selection variable for reactor 2 ($y_2$, rounded internally via round-half-away-from-zero) | Integer | $-0.51$ | $1.49$ |
| $x_7$ | Total feed flow rate | Continuous | $0.0$ | $40.0$ |

## Objective Function

Minimize:

$$
f(x) = 7.5x_5 + 5.5x_6 + 7.0x_3 + 6.0x_4 + 5.0x_7
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= x_3 - 10.0x_5 \le 0 \\
g_2(x) &= x_4 - 10.0x_6 \le 0 \\
g_3(x) &= x_1 - 20.0x_5 \le 0 \\
g_4(x) &= x_2 - 20.0x_6 \le 0 \\
h_1(x) &= x_5 + x_6 - 1.0 = 0 \\
h_2(x) &= z_1 + z_2 - 10.0 = 0 \\
h_3(x) &= x_1 + x_2 - x_7 = 0 \\
h_4(x) &= z_1 x_5 + z_2 x_6 - 10.0 = 0
\end{aligned}
$$

where the intermediate conversion terms are:

$$
\begin{aligned}
z_1 &= 0.9\left(1 - \exp(-0.5x_3)\right)x_1 \\
z_2 &= 0.8\left(1 - \exp(-0.4x_4)\right)x_2
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Equality tolerance $\varepsilon = 10^{-4}$ (each equality constraint is folded as $|h_k(x)| - \varepsilon \le 0$); $x_5$ and $x_6$ are rounded using $\operatorname{sgn}(v)\lfloor |v| + 0.5 \rfloor$. With these official bounds, the four equalities are jointly over-determined, so no exactly feasible point exists in the box and the published optimum is unreachable.
- **Published optimum:** $f(x^*) = 99.2385$.
