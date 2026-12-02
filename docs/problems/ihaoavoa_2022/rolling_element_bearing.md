# Rolling Element Bearing Design Problem

**Source:** {cite}`xiao-2022`

## Problem Overview

This problem optimizes the geometry and internal clearance parameters of a rolling element bearing to maximize its dynamic load-carrying capacity (expressed here as a minimization formulation) subject to geometric, assembly, and curvature constraints.

- **Type:** Single-objective
- **Dimension:** $D = 10$
- **Constraints:** $m = 9$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Pitch diameter $D_m$ | Continuous | $125.0$ | $150.0$ |
| $x_2$ | Ball diameter $D_b$ | Continuous | $10.5$ | $31.5$ |
| $x_3$ | Number of balls $Z$ | Integer (truncated toward zero) | $4$ | $50$ |
| $x_4$ | Inner raceway curvature radius coefficient $f_i$ | Continuous | $0.515$ | $0.6$ |
| $x_5$ | Outer raceway curvature radius coefficient $f_0$ | Continuous | $0.515$ | $0.6$ |
| $x_6$ | Minimum ball diameter factor $K_{d\min}$ | Continuous | $0.4$ | $0.5$ |
| $x_7$ | Maximum ball diameter factor $K_{d\max}$ | Continuous | $0.6$ | $0.7$ |
| $x_8$ | Outer ring strength factor $\theta$ | Continuous | $0.3$ | $0.4$ |
| $x_9$ | Pitch diameter offset factor $e$ | Continuous | $0.02$ | $0.1$ |
| $x_{10}$ | Bearing width factor $C$ | Continuous | $0.6$ | $0.85$ |

## Objective Function

Let $\gamma = \frac{x_2}{x_1}$, and define the auxiliary quantities:

$$
t_1 = 37.91 \left(1 + \left(1.04 \left(\frac{1 - \gamma}{1 + \gamma}\right)^{1.72} \left(\frac{x_4}{x_5} \cdot \frac{2x_5 - 1}{2x_4 - 1}\right)^{0.41}\right)^{10/3}\right)^{-0.3}
$$

$$
f_c = t_1 \cdot \frac{\gamma^{0.3}(1 - \gamma)^{1.39}}{(1 + \gamma)^{1/3}} \left(\frac{2x_4}{2x_4 - 1}\right)^{0.41}
$$

Minimize:

$$
f(x) = \begin{cases} f_c \, x_3^{2/3} x_2^{1.8}, & x_2 \le 25.4 \\ 3.647 \, f_c \, x_3^{2/3} x_2^{1.4}, & x_2 > 25.4 \end{cases}
$$

## Constraints

Let $T = D - d - 2x_2$, and define:

$$
\begin{aligned}
xx &= \left(\frac{D - d}{2} - \frac{3T}{4}\right)^2 + \left(\frac{D}{2} - \frac{T}{4} - x_2\right)^2 - \left(\frac{d}{2} + \frac{T}{4}\right)^2 \\
yy &= 2\left(\frac{D - d}{2} - \frac{3T}{4}\right)\left(\frac{D}{2} - \frac{T}{4} - x_2\right) \\
\theta_0 &= 2\pi - \frac{1}{\cos(xx / yy)}
\end{aligned}
$$

Subject to:

$$
\begin{aligned}
g_1(x) &= \frac{\theta_0}{2 / \sin(x_2 / x_1)} - x_3 + 1 \le 0 \\
g_2(x) &= x_6 (D - d) - 2 x_2 \le 0 \\
g_3(x) &= 2 x_2 - x_7 (D - d) \le 0 \\
g_4(x) &= x_{10} B_w - x_2 \le 0 \\
g_5(x) &= 0.5(D + d) - x_1 \le 0 \\
g_6(x) &= x_1 - (0.5 + x_9)(D + d) \le 0 \\
g_7(x) &= x_8 x_2 - 0.5(D - x_1 - x_2) \le 0 \\
g_8(x) &= 0.515 - x_4 \le 0 \\
g_9(x) &= 0.515 - x_5 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Outer diameter $D = 160$, bore diameter $d = 90$, bearing width $B_w = 30$.
- **Published optimum:** Not reported in source.
