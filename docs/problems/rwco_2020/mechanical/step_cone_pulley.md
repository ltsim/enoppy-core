# Step-Cone Pulley Problem

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem minimizes the weight of a four-step cone pulley drive by choosing the diameters of the four steps and the belt width, subject to eight inequality constraints on belt tension ratios and transmitted power and three belt-length equality constraints.

- **Type:** Single-objective
- **Dimension:** $D = 5$
- **Constraints:** $m = 8$ inequalities, $p = 3$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Step 1 diameter (scaled as $d_1 = 10^{-3} x_1$) | Continuous | $0$ | $60.0$ |
| $x_2$ | Step 2 diameter (scaled as $d_2 = 10^{-3} x_2$) | Continuous | $0$ | $60.0$ |
| $x_3$ | Step 3 diameter (scaled as $d_3 = 10^{-3} x_3$) | Continuous | $0$ | $90.0$ |
| $x_4$ | Step 4 diameter (scaled as $d_4 = 10^{-3} x_4$) | Continuous | $0$ | $90.0$ |
| $x_5$ | Belt width (scaled as $w = 10^{-3} x_5$) | Continuous | $0$ | $90.0$ |

## Objective Function

Minimize:

$$
f(x) = \frac{\rho w \pi}{4} \sum_{k=1}^{4} d_k^2 \left(1 + \left(\frac{N_k}{N}\right)^2\right)
$$

## Constraints

For $k = 1, 2, 3, 4$, define the belt length $C_k$, wrap angle $\theta_k$, tension ratio $R_k$, and transmitted power $P_k$:

$$
\begin{aligned}
C_k &= \frac{\pi d_k}{2} \left(1 + \frac{N_k}{N}\right) + \left(\frac{N_k}{N} - 1\right)^2 \frac{d_k^2}{4 a} + 2 a \\
\theta_k &= \pi - 2 \arcsin\!\left(\operatorname{clip}\!\left(\frac{(N_k / N - 1) d_k}{2 a},\; -1.0,\; 1.0\right)\right) \\
R_k &= \exp(\mu \theta_k), \quad P_k = \frac{s t w (1 - \exp(-\mu \theta_k)) \pi d_k N_k}{60}
\end{aligned}
$$

Subject to:

$$
\begin{aligned}
g_k(x) &= -R_k + 2 \le 0, \quad k = 1, \dots, 4 \\
g_{k+4}(x) &= -P_k + 0.75 \times 745.6998 \le 0, \quad k = 1, \dots, 4 \\
h_1(x) &= C_1 - C_2 = 0 \\
h_2(x) &= C_1 - C_3 = 0 \\
h_3(x) &= C_1 - C_4 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** $N = 350$, $(N_1, N_2, N_3, N_4) = (750, 450, 250, 150)$, $\rho = 7200$, $a = 3$, $\mu = 0.35$, $s = 1.75 \times 10^6$, $t = 0.008$, $\varepsilon = 10^{-4}$.
- **Published optimum:** $f(x^*) = 16.0699$
