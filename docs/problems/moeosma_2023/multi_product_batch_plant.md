# Multi-Product Batch Plant Problem

**Source:** {cite}`luo-2023`

## Problem Overview

This problem models the design and scheduling of a multi-product batch chemical plant with $N = 2$ products processed across $M_{\text{stages}} = 3$ stages. The goal is to simultaneously minimize equipment capital cost, operating cost, and total production time subject to horizon, vessel volume, and cycle-time constraints.

- **Type:** Multi-objective ($M = 3$)
- **Dimension:** $D = 10$
- **Constraints:** $m = 10$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

The unit counts $N_1, N_2, N_3$ are rounded half away from zero ($\operatorname{sign}(x_j)\lfloor |x_j| + 0.5 \rfloor$) before evaluating the objectives and constraints.

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | $N_1$, number of parallel units at stage 1 | Integer | $0.51$ | $3.49$ |
| $x_2$ | $N_2$, number of parallel units at stage 2 | Integer | $0.51$ | $3.49$ |
| $x_3$ | $N_3$, number of parallel units at stage 3 | Integer | $0.51$ | $3.49$ |
| $x_4$ | $V_1$, unit volume at stage 1 | Continuous | $250$ | $2500$ |
| $x_5$ | $V_2$, unit volume at stage 2 | Continuous | $250$ | $2500$ |
| $x_6$ | $V_3$, unit volume at stage 3 | Continuous | $250$ | $2500$ |
| $x_7$ | $T_{L1}$, cycle time for product 1 | Continuous | $6$ | $20$ |
| $x_8$ | $T_{L2}$, cycle time for product 2 | Continuous | $4$ | $16$ |
| $x_9$ | $B_1$, batch size for product 1 | Continuous | $40$ | $700$ |
| $x_{10}$ | $B_2$, batch size for product 2 | Continuous | $10$ | $450$ |

## Objective Functions

Minimize:

$$
\begin{aligned}
f_1(x) &= \sum_{j=1}^3 \alpha_j N_j V_j^{\beta_j} \\
f_2(x) &= 65 \left(\frac{Q_1}{B_1} + \frac{Q_2}{B_2}\right) + 0.08 Q_1 + 0.1 Q_2 \\
f_3(x) &= \frac{Q_1 T_{L1}}{B_1} + \frac{Q_2 T_{L2}}{B_2}
\end{aligned}
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{Q_1 T_{L1}}{B_1} + \frac{Q_2 T_{L2}}{B_2} - H \le 0 \\
g_2(x) &= 2 B_1 + 4 B_2 - V_1 \le 0 \\
g_3(x) &= 3 B_1 + 6 B_2 - V_2 \le 0 \\
g_4(x) &= 4 B_1 + 3 B_2 - V_3 \le 0 \\
g_5(x) &= 8 - T_{L1} N_1 \le 0 \\
g_6(x) &= 20 - T_{L1} N_2 \le 0 \\
g_7(x) &= 8 - T_{L1} N_3 \le 0 \\
g_8(x) &= 16 - T_{L2} N_1 \le 0 \\
g_9(x) &= 4 - T_{L2} N_2 \le 0 \\
g_{10}(x) &= 4 - T_{L2} N_3 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** $N = 2$ products, $M_{\text{stages}} = 3$ stages, horizon $H = 6000$, cost coefficients $\alpha = [250, 250, 250]$, volume exponents $\beta = [0.6, 0.6, 0.6]$, production demands $Q = [40000, 20000]$, size factors $S = \begin{bmatrix} 2 & 3 & 4 \\ 4 & 6 & 3 \end{bmatrix}$, and processing times $T = \begin{bmatrix} 8 & 20 & 8 \\ 16 & 4 & 4 \end{bmatrix}$.
- **Published optimum:** Not reported in source.
