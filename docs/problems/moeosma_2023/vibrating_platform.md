# Vibrating Platform Design Problem

**Source:** {cite}`luo-2023`

## Problem Overview

This problem models the design of a three-layer sandwich vibrating platform beam. The goal is to simultaneously maximize the fundamental natural frequency (minimizing its negation) and minimize material cost subject to total mass and layer thickness constraints.

- **Type:** Multi-objective ($M = 2$)
- **Dimension:** $D = 5$
- **Constraints:** $m = 5$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | $d_1$, inner core half-thickness | Continuous | $0.05$ | $0.5$ |
| $x_2$ | $d_2$, middle layer outer half-thickness | Continuous | $0.2$ | $0.5$ |
| $x_3$ | $d_3$, outer layer outer half-thickness | Continuous | $0.2$ | $0.6$ |
| $x_4$ | $b$, platform width | Continuous | $0.35$ | $0.5$ |
| $x_5$ | $L$, platform length | Continuous | $3$ | $6$ |

## Objective Functions

Let the effective flexural rigidity $EI$ and mass per unit length $\mu$ be defined as:

$$
\begin{aligned}
EI &= \frac{2b}{3} \left(E_1 d_1^3 - E_2 \left(d_1^3 - d_2^3\right) - E_3 \left(d_2^3 - d_3^3\right)\right) \\
\mu &= 2b \left(\rho_1 d_1 - \rho_2 (d_1 - d_2) - \rho_3 (d_2 - d_3)\right)
\end{aligned}
$$

Minimize:

$$
\begin{aligned}
f_1(x) &= -\frac{\pi}{2 L^2} \sqrt{\left|\frac{EI}{\mu}\right|} \\
f_2(x) &= 2 b L \left(C_1 d_1 - C_2 (d_1 - d_2) - C_3 (d_2 - d_3)\right)
\end{aligned}
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= \mu L - 2800 \le 0 \\
g_2(x) &= d_1 - d_2 \le 0 \\
g_3(x) &= d_2 - d_1 - 0.15 \le 0 \\
g_4(x) &= d_2 - d_3 \le 0 \\
g_5(x) &= d_3 - d_2 - 0.01 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Young's moduli $E_1 = 1.6$, $E_2 = 70$, $E_3 = 200$; densities $\rho_1 = 100$, $\rho_2 = 2770$, $\rho_3 = 7780$; unit material costs $C_1 = 500$, $C_2 = 1500$, $C_3 = 800$.
- **Published optimum:** Not reported in source.
