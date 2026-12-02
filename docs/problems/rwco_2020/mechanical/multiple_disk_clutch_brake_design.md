# Multiple Disk Clutch Brake Design

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem minimizes the mass of a multiple-disk clutch brake over five design variables (inner radius, outer radius, disk thickness, actuating force, and number of friction surfaces), subject to eight mechanical, thermal, and geometric inequality constraints.

- **Type:** Single-objective
- **Dimension:** $D = 5$
- **Constraints:** $m = 8$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Inner radius ($r_i$) | Continuous | $60$ | $80.99$ |
| $x_2$ | Outer radius ($r_o$) | Continuous | $90$ | $110.99$ |
| $x_3$ | Disk thickness ($t$) | Continuous | $1$ | $3.99$ |
| $x_4$ | Actuating force ($F$) | Continuous | $0$ | $1000.99$ |
| $x_5$ | Number of friction surfaces ($Z$) | Continuous | $2$ | $9.99$ |

## Objective Function

Minimize:

$$
f(x) = \pi (x_2^2 - x_1^2) x_3 (x_5 + 1) \rho
$$

## Constraints

Using the intermediate quantities:

$$
\begin{aligned}
R_{sr} &= \frac{2}{3} \frac{x_2^3 - x_1^3}{x_2^2 x_1^2}, \quad V_{sr} = \frac{\pi R_{sr} n}{30}, \quad A = \pi (x_2^2 - x_1^2) \\
P_{rz} &= \frac{x_4}{A}, \quad \omega = \frac{\pi n}{30}, \quad M_h = \frac{2}{3} \mu x_4 x_5 \frac{x_2^3 - x_1^3}{x_2^2 - x_1^2}, \quad T = \frac{I_z \omega}{M_h + M_f}
\end{aligned}
$$

Subject to:

$$
\begin{aligned}
g_1(x) &= -x_2 + x_1 + \Delta r \le 0 \\
g_2(x) &= (x_5 + 1)(x_3 + \delta) - L_{\max} \le 0 \\
g_3(x) &= P_{rz} - P_{\max} \le 0 \\
g_4(x) &= P_{rz} V_{sr} - P_{\max} V_{sr,\max} \le 0 \\
g_5(x) &= V_{sr} - V_{sr,\max} \le 0 \\
g_6(x) &= T - T_{\max} \le 0 \\
g_7(x) &= s M_s - M_h \le 0 \\
g_8(x) &= -T \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** $M_f = 3$, $M_s = 40$, $I_z = 55$, $n = 250$, $T_{\max} = 15$, $s = 1.5$, $\delta = 0.5$, $V_{sr,\max} = 10$, $\rho = 7.8 \times 10^{-6}$, $P_{\max} = 1$, $\mu = 0.6$, $L_{\max} = 30$, $\Delta r = 20$. Eight inequality constraints are evaluated.
- **Published optimum:** $f(x^*) = 0.2352$
