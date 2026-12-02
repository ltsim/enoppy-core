# Hydro-Static Thrust Bearing Design

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem models the power-loss minimization of a hydrostatic thrust bearing subject to load-carrying capacity, inlet pressure, oil temperature rise, minimum film thickness, and geometric constraints. The four continuous design variables govern the bearing step radius, recess radius, oil viscosity, and lubricant flow rate.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 7$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Bearing step radius ($R$) | Continuous | $1$ | $16$ |
| $x_2$ | Recess radius ($R_o$) | Continuous | $1$ | $16$ |
| $x_3$ | Oil viscosity ($\mu$) | Continuous | $10^{-6}$ | $16 \times 10^{-6}$ |
| $x_4$ | Lubricant flow rate ($Q$) | Continuous | $1$ | $16$ |

## Objective Function

Minimize the total power loss (with non-finite values sanitized to $10^4$):

$$
f(x) = \frac{Q P_o / 0.7 + E_f}{12}
$$

where the intermediate quantities are defined as:

$$
\begin{aligned}
P &= \frac{\log_{10}\!\left(\log_{10}\!\left(8.122 \times 10^6 \mu + 0.8\right)\right) - C_1}{NN} \\
\Delta T &= 2\left(10^P - 560\right) \\
E_f &= 9336 \, Q \, \gamma \, C \, \Delta T \\
h &= \left(\frac{2\pi N}{60}\right)^2 \frac{2\pi \mu}{E_f}\left(\frac{R^4 - R_o^4}{4}\right) - 10^{-5} \\
P_o &= \frac{6 \mu Q}{\pi h^3} \ln\!\left(\frac{R}{R_o}\right) \\
W &= \frac{\pi P_o}{2} \frac{R^2 - R_o^2}{\ln(R / R_o) - 10^{-5}}
\end{aligned}
$$

## Constraints

Subject to (with non-finite values sanitized to $10^4$):

$$
\begin{aligned}
g_1(x) &= W_s - W \le 0 \\
g_2(x) &= P_o - P_{\max} \le 0 \\
g_3(x) &= \Delta T - \Delta T_{\max} \le 0 \\
g_4(x) &= h_{\min} - h \le 0 \\
g_5(x) &= R_o - R \le 0 \\
g_6(x) &= \frac{\gamma}{g_g P_o} \frac{Q}{2\pi R h} - 0.001 \le 0 \\
g_7(x) &= \frac{W}{\pi\left(R^2 - R_o^2\right) + 10^{-5}} - 5000 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** $\gamma = 0.0307$, $C = 0.5$, $NN = -3.55$, $C_1 = 10.04$, $W_s = 101000$, $P_{\max} = 1000$, $\Delta T_{\max} = 50$, $h_{\min} = 0.001$, $g_g = 386.4$, and $N = 750$.
- **Published optimum:** $f(x^*) = 1616.1198$
