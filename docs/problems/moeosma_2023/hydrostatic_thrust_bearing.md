# Hydrostatic Thrust Bearing Design Problem

**Source:** {cite}`luo-2023`

## Problem Overview

This problem models the design of a hydrostatic thrust bearing supporting an axial load. The goal is to simultaneously minimize total power loss and oil mass flow rate subject to load-carrying capacity, inlet pressure, temperature rise, film thickness, and geometric constraints.

- **Type:** Multi-objective ($M = 2$)
- **Dimension:** $D = 4$
- **Constraints:** $m = 7$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | $R$, bearing step radius | Continuous | $1.0$ | $16.0$ |
| $x_2$ | $R_0$, recess radius | Continuous | $1.0$ | $16.0$ |
| $x_3$ | $\mu$, oil viscosity | Continuous | $10^{-6}$ | $1.6 \times 10^{-5}$ |
| $x_4$ | $Q$, oil flow rate | Continuous | $1.0$ | $16.0$ |

## Objective Functions

Let the intermediate bearing quantities be defined as:

$$
\begin{aligned}
P &= \frac{\log_{10}\!\left(\log_{10}\!\left(8.122 \times 10^6 \mu + 0.8\right)\right) - C_1}{n} \\
\Delta T &= 2 \left(10^P - 560\right) \\
E_f &= 9336 Q \gamma C \Delta T \\
h &= \left(\frac{2\pi N}{60}\right)^2 \frac{2\pi \mu}{E_f} \frac{R^4 - R_0^4}{4} \\
P_{0,\text{obj}} &= 6 \mu Q
\end{aligned}
$$

Minimize:

$$
\begin{aligned}
f_1(x) &= \frac{1}{12} \left(\frac{Q P_{0,\text{obj}}}{0.7} + E_f\right) \\
f_2(x) &= \frac{\gamma}{g P_{0,\text{obj}}} \frac{Q}{2\pi R h}
\end{aligned}
$$

## Constraints

Using $P_{0,\text{con}} = 6 \mu Q \ln(R / R_0)$ and $W = \frac{\pi P_{0,\text{con}}}{2}$, subject to:

$$
\begin{aligned}
g_1(x) &= W_s - W \le 0 \\
g_2(x) &= P_{0,\text{con}} - P_{\max} \le 0 \\
g_3(x) &= \Delta T - \Delta T_{\max} \le 0 \\
g_4(x) &= h_{\min} - h \le 0 \\
g_5(x) &= R_0 - R \le 0 \\
g_6(x) &= \frac{\gamma}{g P_{0,\text{con}}} \frac{Q}{2\pi R h} - 0.001 \le 0 \\
g_7(x) &= \frac{W}{\pi (R^2 - R_0^2)} - 5000 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** $\gamma = 0.0307$, $g = 386.4$, $N = 750$, $W_s = 101000$, $P_{\max} = 1000$, $\Delta T_{\max} = 50$, $h_{\min} = 0.001$, $C = 0.5$, $C_1 = 10.04$, $n = -3.55$.
- **Published optimum:** Not reported in source.
- **Formulation notes:** Film thickness, inlet pressure, and load expressions differ from the authors' code, resulting in different values for both objectives and several constraints. See [Formulation Notes](../../formulations.md#open-discrepancies).
