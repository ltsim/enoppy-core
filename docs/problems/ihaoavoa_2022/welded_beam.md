# Welded Beam Design Problem

**Source:** {cite}`xiao-2022`

## Problem Overview

This problem minimizes the fabrication cost of a welded beam subject to constraints on weld shear stress, bending stress in the beam, end deflection, buckling load on the bar, and geometric side constraints.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 7$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Weld thickness $h$ | Continuous | $0.1$ | $2.0$ |
| $x_2$ | Length of clamped bar $l$ | Continuous | $0.1$ | $10.0$ |
| $x_3$ | Height of bar $t$ | Continuous | $0.1$ | $10.0$ |
| $x_4$ | Thickness of bar $b$ | Continuous | $0.1$ | $2.0$ |

## Objective Function

Minimize:

$$
f(x) = 1.10471 x_1^2 x_2 + 0.04811 x_3 x_4 (14 + x_2)
$$

## Constraints

Define the intermediate quantities:

$$
\begin{aligned}
P_c &= \frac{4.013 E \sqrt{x_3^2 x_4^6 / 36}}{L^2} \left(1 - \frac{x_3 \sqrt{E / (4G)}}{2L}\right) \\
\theta_z &= \frac{6 P L^3}{E x_3^2 x_4}, \qquad \sigma_z = \frac{6 P L}{E x_3^2 x_4} \\
J &= 2 \sqrt{2} x_1 x_2 \left(\frac{x_2^2}{4} + \left(\frac{x_1 + x_3}{2}\right)^2\right) \\
R &= \sqrt{\frac{x_2^2}{4} + \frac{(x_1 + x_3)^2}{4}}, \qquad M = P\left(L + \frac{x_2}{2}\right) \\
\tau_1 &= \frac{P}{\sqrt{2} x_1 x_2}, \qquad \tau_2 = \frac{M R}{J}, \qquad \tau = \sqrt{\tau_1^2 + 2\tau_1\tau_2 \frac{x_2}{2R} + \tau_2^2}
\end{aligned}
$$

Subject to:

$$
\begin{aligned}
g_1(x) &= \tau - \tau_{\max} \le 0 \\
g_2(x) &= \sigma_z - \sigma_{\max} \le 0 \\
g_3(x) &= \theta_z - \theta_{\max} \le 0 \\
g_4(x) &= x_1 - x_4 \le 0 \\
g_5(x) &= P - P_c \le 0 \\
g_6(x) &= 0.125 - x_1 \le 0 \\
g_7(x) &= 1.10471 x_1^2 + 0.04811 x_3 x_4 (14 + x_2) - 5 \le 0
\end{aligned}
$$

*(Note: $\sigma_z$ includes $E$ in the denominator as printed in {cite}`xiao-2022`.)*

## Constants and Published Baseline

- **Parameters:** $L = 14$, $E = 30 \times 10^6$, $G = 12 \times 10^6$, $\theta_{\max} = 0.25$, $\tau_{\max} = 13600$, $\sigma_{\max} = 30000$, $P = 6000$.
- **Published optimum:** Not reported in source.
- **Formulation notes:** See [Formulation Notes](../../formulations.md#kept-as-published).
