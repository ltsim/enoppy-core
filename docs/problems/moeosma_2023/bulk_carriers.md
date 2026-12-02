# Bulk Carriers Design Problem

**Source:** {cite}`luo-2023`

## Problem Overview

This problem models the preliminary design of a bulk carrier ship, balancing transportation cost, lightship weight, and annual cargo capacity subject to naval architecture, stability, and capacity constraints. The goal is to simultaneously minimize unit transportation cost and lightship weight while maximizing annual cargo capacity (minimizing $-C_a$).

- **Type:** Multi-objective ($M = 3$)
- **Dimension:** $D = 6$
- **Constraints:** $m = 9$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | $L$, ship length | Continuous | $150$ | $274.32$ |
| $x_2$ | $B$, ship beam | Continuous | $20$ | $32.31$ |
| $x_3$ | $D$, ship depth | Continuous | $13$ | $25$ |
| $x_4$ | $T$, ship draft | Continuous | $10$ | $11.71$ |
| $x_5$ | $V_k$, ship speed | Continuous | $14.0$ | $18.0$ |
| $x_6$ | $C_B$, block coefficient | Continuous | $0.63$ | $0.75$ |

## Objective Functions

Let the intermediate naval architecture quantities be defined as:

$$
\begin{aligned}
S_d &= \frac{5000 V_k}{24} \\
W_s &= 0.034 L^{1.7} B^{0.7} D^{0.4} C_B^{0.5} \\
W_o &= L^{0.8} B^{0.6} D^{0.3} C_B^{0.1} \\
a &= 4456.51 - 8105.61 C_B + 4977.06 C_B^2 \\
b &= -6960.32 + 12817 C_B - 10847.2 C_B^2 \\
F_n &= \frac{0.5144 V_k}{(9.8065 L)^{0.5}} \\
P &= \frac{(1.025 L B T C_B)^{2/3} V_k^3}{a + b F_n} \\
W_m &= 0.17 P^{0.9} \\
W_{ls} &= W_s + W_o + W_m \\
D_{wt} &= 1.025 L B T C_B - W_{ls} \\
D_c &= \frac{0.19 \cdot 24 P}{1000} + 0.2 \\
D_{cwt} &= D_{wt} - D_c (S_d + 5) - 2 D_{wt}^{0.5} \\
R_{tpa} &= \frac{350}{S_d + \frac{2 D_{cwt}}{8000} + 1} \\
C_a &= D_{cwt} R_{tpa} \\
C_v &= R_{tpa} \left(105 D_c S_d + 6.3 D_{wt}^{0.8}\right) \\
C_r &= 40000 D_{wt}^{0.3} \\
C_c &= 2.6 \left(2000 W_s^{0.85} + 3500 W_o + 2400 P^{0.8}\right)
\end{aligned}
$$

Minimize:

$$
\begin{aligned}
f_1(x) &= \frac{C_c + C_r + C_v}{C_a} \\
f_2(x) &= W_{ls} \\
f_3(x) &= -C_a
\end{aligned}
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= -\frac{L}{B} + 6 \le 0 \\
g_2(x) &= \frac{L}{D} - 15 \le 0 \\
g_3(x) &= -\frac{L}{T} - 19 \le 0 \\
g_4(x) &= T - 0.45 D_{wt}^{0.31} \le 0 \\
g_5(x) &= T - 0.7 D - 0.7 \le 0 \\
g_6(x) &= F_n - 0.32 \le 0 \\
g_7(x) &= -0.53 T - \frac{(0.085 C_B - 0.002) B^2}{T C_B} + (1 + 0.52 D) + 0.07 B \le 0 \\
g_8(x) &= -D_{wt} + 3000 \le 0 \\
g_9(x) &= D_{wt} - 500000 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All empirical coefficients and constants are inline in the objective and constraint expressions above.
- **Published optimum:** Not reported in source.
- **Formulation notes:** The capital cost factor is $2.6$ (versus $0.2 \times 1.3$ in the authors' code) and $g_3(x) = -L/T - 19$ (versus $L/T - 19$ in the authors' code). See [Formulation Notes](../../formulations.md#open-discrepancies).
