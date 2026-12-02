# Robot Gripper Problem

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem optimizes the link dimensions and offset angle of a planar robot gripper mechanism to minimize the difference between its minimum and maximum gripping forces over the actuator stroke, subject to seven kinematic and geometric inequality constraints.

- **Type:** Single-objective
- **Dimension:** $D = 7$
- **Constraints:** $m = 7$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Link length $a$ | Continuous | $10$ | $150$ |
| $x_2$ | Link length $b$ | Continuous | $10$ | $150$ |
| $x_3$ | Link length $c$ | Continuous | $100$ | $200$ |
| $x_4$ | Offset distance $e$ | Continuous | $0$ | $50$ |
| $x_5$ | Link length $f$ | Continuous | $10$ | $150$ |
| $x_6$ | Actuator stroke reference length $l$ | Continuous | $100$ | $300$ |
| $x_7$ | Geometric angle $\delta$ | Continuous | $1$ | $3.14$ |

## Objective Function

For actuator displacement $z \in [0, Z_{\max}]$, let $r(z) = l - z$, $s(z) = \sqrt{r(z)^2 + e^2}$, and

$$
\phi_1(z) = \arccos\!\left(\frac{a^2 + r(z)^2 + e^2 - b^2}{2 a s(z)}\right), \quad \phi_2(z) = \arccos\!\left(\frac{b^2 + r(z)^2 + e^2 - a^2}{2 b s(z)}\right)
$$

Define $F_1(x)$ and $F_2(x)$ via bounded 1-D minimization (with tolerance $10^{-6}$):

$$
F_n(x) = \min_{z \in [0, Z_{\max}]} \left(\text{sign}_n \cdot \frac{P b \sin(\phi_1(z) + \phi_2(z))}{2 c \cos(\phi_1(z) + \arctan(e / r(z)))}\right), \quad \text{sign}_1 = +1,\; \text{sign}_2 = -1
$$

where non-finite values or solver failures are replaced by $10^4$. Minimize:

$$
f(x) = -F_2(x) - F_1(x)
$$

## Constraints

Using the intermediate angles and jaw displacements (with non-finite values replaced by $10^4$):

$$
\begin{aligned}
\beta_0 &= \arccos\!\left(\frac{b^2 + l^2 + e^2 - a^2}{2 b \sqrt{l^2 + e^2}}\right) - \arctan\!\left(\frac{e}{l}\right) \\
\beta_m &= \arccos\!\left(\frac{b^2 + (l - Z_{\max})^2 + e^2 - a^2}{2 b \sqrt{(l - Z_{\max})^2 + e^2}}\right) - \arctan\!\left(\frac{e}{l - Z_{\max}}\right) \\
Y_{x,\min} &= 2 (e + f + c \sin(\beta_m + \delta)), \quad Y_{x,\max} = 2 (e + f + c \sin(\beta_0 + \delta))
\end{aligned}
$$

Subject to:

$$
\begin{aligned}
g_1(x) &= Y_{x,\min} - Y_{\min} \le 0 \\
g_2(x) &= -Y_{x,\min} \le 0 \\
g_3(x) &= Y_{\max} - Y_{x,\max} \le 0 \\
g_4(x) &= Y_{x,\max} - Y_G \le 0 \\
g_5(x) &= l^2 + e^2 - (a + b)^2 \le 0 \\
g_6(x) &= b^2 - (a - e)^2 - (l - Z_{\max})^2 \le 0 \\
g_7(x) &= Z_{\max} - l \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** $Y_{\min} = 50$, $Y_{\max} = 100$, $Y_G = 150$, $Z_{\max} = 99.9999$, $P = 100.0$.
- **Published optimum:** $f(x^*) = 2.5288$
