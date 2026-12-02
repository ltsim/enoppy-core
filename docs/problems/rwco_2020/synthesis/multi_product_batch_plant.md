# Multi-Product Batch Plant

**Source:** {cite}`kumar-2020`

## Problem Overview

This mixed-integer nonlinear programming problem models the capital-cost optimization of a three-stage, two-product chemical batch plant. The decision variables determine the integer number of parallel units in each stage, the continuous unit volumes, and the cycle times and batch sizes for each product, subject to production-horizon, sizing, and cycle-time constraints.

- **Type:** Single-objective
- **Dimension:** $D = 10$
- **Constraints:** $m = 10$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Number of parallel units in stage 1 ($N_1$, rounded internally via round-half-away-from-zero) | Integer | $0.51$ | $3.49$ |
| $x_2$ | Number of parallel units in stage 2 ($N_2$, rounded internally via round-half-away-from-zero) | Integer | $0.51$ | $3.49$ |
| $x_3$ | Number of parallel units in stage 3 ($N_3$, rounded internally via round-half-away-from-zero) | Integer | $0.51$ | $3.49$ |
| $x_4$ | Unit volume in stage 1 ($V_1$) | Continuous | $250.0$ | $2500.0$ |
| $x_5$ | Unit volume in stage 2 ($V_2$) | Continuous | $250.0$ | $2500.0$ |
| $x_6$ | Unit volume in stage 3 ($V_3$) | Continuous | $250.0$ | $2500.0$ |
| $x_7$ | Cycle time for product 1 ($TL_1$) | Continuous | $6.0$ | $20.0$ |
| $x_8$ | Cycle time for product 2 ($TL_2$) | Continuous | $4.0$ | $16.0$ |
| $x_9$ | Batch size for product 1 ($B_1$) | Continuous | $40.0$ | $700.0$ |
| $x_{10}$ | Batch size for product 2 ($B_2$) | Continuous | $10.0$ | $450.0$ |

## Objective Function

Minimize:

$$
f(x) = \text{ALP} \cdot \left(N_1 V_1^{\text{BETA}} + N_2 V_2^{\text{BETA}} + N_3 V_3^{\text{BETA}}\right) = 250.0\left(N_1 V_1^{0.6} + N_2 V_2^{0.6} + N_3 V_3^{0.6}\right)
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{Q_1 TL_1}{B_1} + \frac{Q_2 TL_2}{B_2} - H \le 0 \\
g_2(x) &= S_{0,0} B_1 + S_{1,0} B_2 - V_1 = 2.0 B_1 + 4.0 B_2 - V_1 \le 0 \\
g_3(x) &= S_{0,1} B_1 + S_{1,1} B_2 - V_2 = 3.0 B_1 + 6.0 B_2 - V_2 \le 0 \\
g_4(x) &= S_{0,2} B_1 + S_{1,2} B_2 - V_3 = 4.0 B_1 + 3.0 B_2 - V_3 \le 0 \\
g_5(x) &= T_{0,0} - N_1 TL_1 = 8.0 - N_1 TL_1 \le 0 \\
g_6(x) &= T_{0,1} - N_2 TL_1 = 20.0 - N_2 TL_1 \le 0 \\
g_7(x) &= T_{0,2} - N_3 TL_1 = 8.0 - N_3 TL_1 \le 0 \\
g_8(x) &= T_{1,0} - N_1 TL_2 = 16.0 - N_1 TL_2 \le 0 \\
g_9(x) &= T_{1,1} - N_2 TL_2 = 4.0 - N_2 TL_2 \le 0 \\
g_{10}(x) &= T_{1,2} - N_3 TL_2 = 4.0 - N_3 TL_2 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Size-factor matrix $S = \begin{bmatrix} 2.0 & 3.0 & 4.0 \\ 4.0 & 6.0 & 3.0 \end{bmatrix}$, processing-time matrix $T = \begin{bmatrix} 8.0 & 20.0 & 8.0 \\ 16.0 & 4.0 & 4.0 \end{bmatrix}$, time horizon $H = 6000.0$, cost coefficient $\text{ALP} = 250.0$, cost exponent $\text{BETA} = 0.6$, and product demands $Q_1 = 40000.0$, $Q_2 = 20000.0$. Integer counts $N_1, N_2, N_3$ are rounded using $\operatorname{sgn}(v)\lfloor |v| + 0.5 \rfloor$.
- **Published optimum:** $f(x^*) = 53638.9427$ (lies on the boundary of a slightly larger box than the bounds above; inside these bounds the constrained optimum sits on the $V_1$ lower bound at roughly $6.6 \times 10^4$).
