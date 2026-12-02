# Car Side Impact Design Problem

**Source:** {cite}`luo-2023`

## Problem Overview

This problem models the crashworthiness design of a vehicle side structure under side-impact loading. The goal is to simultaneously minimize vehicle structural weight, pubic symphysis force, and average rib/door velocity subject to occupant injury and structural intrusion limits.

- **Type:** Multi-objective ($M = 3$)
- **Dimension:** $D = 7$
- **Constraints:** $m = 10$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Structural thickness parameter $x_1$ | Continuous | $0.5$ | $1.5$ |
| $x_2$ | Structural thickness parameter $x_2$ | Continuous | $0.45$ | $1.35$ |
| $x_3$ | Structural thickness parameter $x_3$ | Continuous | $0.5$ | $1.5$ |
| $x_4$ | Structural thickness parameter $x_4$ | Continuous | $0.5$ | $1.5$ |
| $x_5$ | Structural thickness parameter $x_5$ | Continuous | $0.875$ | $2.625$ |
| $x_6$ | Structural thickness parameter $x_6$ | Continuous | $0.4$ | $1.2$ |
| $x_7$ | Structural thickness parameter $x_7$ | Continuous | $0.4$ | $1.2$ |

## Objective Functions

Let the intermediate velocity terms be defined as:

$$
\begin{aligned}
V_{\text{mbp}} &= 10.58 - 0.67275 x_2 - 0.674 x_1 x_2 \\
V_{\text{fd}} &= 16.45 - 0.489 x_3 x_7 - 0.843 x_5 x_6
\end{aligned}
$$

Minimize:

$$
\begin{aligned}
f_1(x) &= 4.90 x_1 + 6.67 x_2 + 6.98 x_3 + 4.01 x_4 + 1.78 x_5 + 10^{-5} x_6 + 2.73 x_7 + 1.98 \\
f_2(x) &= 4.72 - 0.19 x_2 x_3 - 0.5 x_4 \\
f_3(x) &= 0.5 \left(V_{\text{mbp}} + V_{\text{fd}}\right)
\end{aligned}
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= 1.16 - 0.0092928 x_3 - 0.3717 x_2 x_4 - 1 \le 0 \\
g_2(x) &= 0.261 - 0.06486 x_1 + 0.0154464 x_6 - 0.0159 x_1 x_2 - 0.019 x_2 x_7 + 0.0144 x_3 x_5 - 0.32 \le 0 \\
g_3(x) &= 0.214 - 0.0587118 x_1 + 0.018 x_2^2 + 0.030408 x_3 + 0.00817 x_5 + 0.03099 x_2 x_6 - 0.018 x_2 x_7 - 0.00364 x_5 x_6 - 0.32 \le 0 \\
g_4(x) &= 0.74 - 0.61 x_2 + 0.227 x_2^2 - 0.031296 x_3 - 0.031872 x_7 - 0.32 \le 0 \\
g_5(x) &= 28.98 + 3.818 x_3 + 1.27296 x_6 - 2.68065 x_7 - 4.2 x_1 x_2 - 32 \le 0 \\
g_6(x) &= 33.86 - 3.795 x_2 + 2.95 x_3 - 3.4431 x_7 - 5.057 x_1 x_2 + 1.45728 - 32 \le 0 \\
g_7(x) &= 46.36 - 4.4505 x_1 - 9.9 x_2 - 32 \le 0 \\
g_8(x) &= 4.72 - 0.19 x_2 x_3 - 0.5 x_4 - 4 \le 0 \\
g_9(x) &= V_{\text{mbp}} - 9.9 \le 0 \\
g_{10}(x) &= V_{\text{fd}} - 15.7 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Weight objective linear coefficients $c_1 = [4.90, 6.67, 6.98, 4.01, 1.78, 10^{-5}, 2.73]$ with constant offset $1.98$.
- **Published optimum:** Not reported in source.
- **Formulation notes:** Constraint $g_4(x)$ adds $0.018 x_2^2$ (yielding $0.227 x_2^2$), whereas the authors' code subtracts it. See [Formulation Notes](../../formulations.md#open-discrepancies).
