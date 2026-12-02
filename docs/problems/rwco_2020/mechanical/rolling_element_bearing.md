# Rolling Element Bearing

**Source:** {cite}`kumar-2020`

## Problem Overview

This mixed-discrete mechanical design problem maximizes the dynamic load-carrying capacity (formulated as minimizing its negative, or equivalently maximizing the capacity expression as defined below) of a rolling element bearing. Ten design variables—nine continuous and one discrete ball count—govern the bearing pitch diameter, ball diameter, number of balls, raceway curvature coefficients, and geometric clearance parameters.

- **Type:** Single-objective
- **Dimension:** $D = 10$
- **Constraints:** $m = 9$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Pitch diameter ($D_m$) | Continuous | $125$ | $150$ |
| $x_2$ | Ball diameter ($D_b$) | Continuous | $10.5$ | $31.5$ |
| $x_3$ | Number of balls ($Z$, rounded to nearest integer) | Discrete | $4.51$ | $50.49$ |
| $x_4$ | Inner raceway curvature coefficient ($f_i$) | Continuous | $0.515$ | $0.6$ |
| $x_5$ | Outer raceway curvature coefficient ($f_o$) | Continuous | $0.515$ | $0.6$ |
| $x_6$ | Minimum ball-diameter factor ($K_{D\min}$) | Continuous | $0.4$ | $0.5$ |
| $x_7$ | Maximum ball-diameter factor ($K_{D\max}$) | Continuous | $0.6$ | $0.7$ |
| $x_8$ | Outer-ring thickness parameter ($\varepsilon$) | Continuous | $0.3$ | $0.4$ |
| $x_9$ | Pitch-diameter tolerance factor ($e$) | Continuous | $0.02$ | $0.1$ |
| $x_{10}$ | Bearing width factor ($\chi$) | Continuous | $0.6$ | $0.85$ |

## Objective Function

With $\gamma = D_b / D_m$ and

$$
f_c = 37.91 \left(1 + \left(1.04 \left(\frac{1-\gamma}{1+\gamma}\right)^{1.72} \left(\frac{f_i(2f_o - 1)}{f_o(2f_i - 1)}\right)^{0.41}\right)^{10/3}\right)^{-0.3} \frac{\gamma^{0.3}(1-\gamma)^{1.39}}{(1+\gamma)^{1/3}} \left(\frac{2f_i}{2f_i - 1}\right)^{0.41}
$$

minimize (with non-finite values sanitized to $10^4$):

$$
f(x) = \begin{cases} f_c Z^{2/3} D_b^{1.8} & \text{if } D_b \le 25.4 \\ 3.647 f_c Z^{2/3} D_b^{1.4} & \text{if } D_b > 25.4 \end{cases}
$$

## Constraints

With $T = D - d - 2D_b$,

$$
\phi_o = 2\pi - 2\arccos\!\left(\frac{\left(0.5(D - d) - 0.75T\right)^2 + \left(0.5D - 0.25T - D_b\right)^2 - \left(0.5d + 0.25T\right)^2}{2\left(0.5(D - d) - 0.75T\right)\left(0.5D - 0.25T - D_b\right)}\right)
$$

subject to (with non-finite values sanitized to $10^4$):

$$
\begin{aligned}
g_1(x) &= Z - 1 - \frac{\phi_o}{2\arcsin\!\left(\operatorname{clip}(D_b / D_m, -1, 1)\right)} \le 0 \\
g_2(x) &= K_{D\min}(D - d) - 2D_b \le 0 \\
g_3(x) &= 2D_b - K_{D\max}(D - d) \le 0 \\
g_4(x) &= \chi B_w - D_b \le 0 \\
g_5(x) &= 0.5(D + d) - D_m \le 0 \\
g_6(x) &= D_m - (0.5 + e)(D + d) \le 0 \\
g_7(x) &= \varepsilon D_b - 0.5(D - D_m - D_b) \le 0 \\
g_8(x) &= 0.515 - f_i \le 0 \\
g_9(x) &= 0.515 - f_o \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Outer diameter $D = 160$, bore diameter $d = 90$, and bearing width $B_w = 30$.
- **Published optimum:** $f(x^*) = 14614.1357$
