# Optimal Operation of Alkylation Unit

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem models the optimal steady-state operation of a chemical alkylation unit in petroleum refining. The objective is to maximize profit (formulated as minimizing the negative profit) by adjusting feed rates, recycle ratios, acid strength, and reactor operating conditions subject to process material balances and product quality limits.

- **Type:** Single-objective
- **Dimension:** $D = 7$
- **Constraints:** $m = 14$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Olefin feed rate | Continuous | $1000.0$ | $2000.0$ |
| $x_2$ | Isobutane recycle rate | Continuous | $0.0$ | $100.0$ |
| $x_3$ | Acid addition rate / alkylate yield variable | Continuous | $2000.0$ | $4000.0$ |
| $x_4$ | Alkylate product / acid strength parameter | Continuous | $0.0$ | $100.0$ |
| $x_5$ | Motor octane number | Continuous | $0.0$ | $100.0$ |
| $x_6$ | Isobutane-to-olefin ratio | Continuous | $0.0$ | $20.0$ |
| $x_7$ | F-4 performance number | Continuous | $0.0$ | $200.0$ |

## Objective Function

Minimize:

$$
f(x) = -1.715 x_1 - 0.035 x_1 x_6 - 4.0565 x_3 - 10.0 x_2 + 0.063 x_3 x_5
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= 0.0059553571 x_6^2 x_1 + 0.88392857 x_3 - 0.1175625 x_6 x_1 - x_1 \le 0 \\
g_2(x) &= 1.1088 x_1 + 0.1303533 x_1 x_6 - 0.0066033 x_1 x_6^2 - x_3 \le 0 \\
g_3(x) &= 6.66173269 x_6^2 + 172.39878 x_5 - 56.596669 x_4 - 191.20592 x_6 - 10000.0 \le 0 \\
g_4(x) &= 1.08702 x_6 + 0.32175 x_4 - 0.03762 x_6^2 - x_5 + 56.85075 \le 0 \\
g_5(x) &= 0.006198 x_7 x_4 x_3 + 2462.3121 x_2 - 25.125634 x_2 x_4 - x_3 x_4 \le 0 \\
g_6(x) &= 161.18996 x_3 x_4 + 5000.0 x_2 x_4 - 489510.0 x_2 - x_3 x_4 x_7 \le 0 \\
g_7(x) &= 0.33 x_7 - x_5 + 44.333333 \le 0 \\
g_8(x) &= 0.022556 x_5 - 0.007595 x_7 - 1.0 \le 0 \\
g_9(x) &= 0.00061 x_3 - 0.0005 x_1 - 1.0 \le 0 \\
g_{10}(x) &= 0.819672 x_1 - x_3 + 0.819672 \le 0 \\
g_{11}(x) &= 24500.0 x_2 - 250.0 x_2 x_4 - x_3 x_4 \le 0 \\
g_{12}(x) &= 1020.4082 x_4 x_2 + 1.2244898 x_3 x_4 - 100000.0 x_2 \le 0 \\
g_{13}(x) &= 6.25 x_1 x_6 + 6.25 x_1 - 7.625 x_3 - 100000.0 \le 0 \\
g_{14}(x) &= 1.22 x_3 - x_6 x_1 - x_1 + 1.0 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All process regression and balance coefficients appear inline in the objective and inequality constraints.
- **Published optimum:** $f(x^*) = -4529.1197$
