# Welded Beam Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A cantilevered steel beam is welded to a rigid support and loaded at its free tip. The objective is to minimize the total fabrication cost of the weld and beam material subject to shear stress, bending stress, side, cost, minimum weld thickness, end deflection, and buckling load constraints.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 7$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Weld thickness $h$ | Continuous | $0.1$ | $2.0$ |
| $x_2$ | Length of welded joint $l$ | Continuous | $0.1$ | $10.0$ |
| $x_3$ | Beam height $t$ | Continuous | $0.1$ | $10.0$ |
| $x_4$ | Beam thickness $b$ | Continuous | $0.1$ | $2.0$ |

## Objective Function

Minimize:

$$
f(x) = 1.10471 x_1^2 x_2 + 0.04811 x_3 x_4 (14.0 + x_2)
$$

## Constraints

Using the intermediate shear stress $\tau(x)$, bending stress $\sigma(x)$, end deflection $\delta(x)$, and buckling load $P_c(x)$ expressions:

$$
\begin{aligned}
P_c(x) &= \frac{4.013 E \sqrt{x_3^2 x_4^6 / 36}}{L^2} \left(1 - \frac{x_3 \sqrt{E / (4 G)}}{2 L}\right) \\
J &= 2 \left(\sqrt{2} x_1 x_2 \left(\frac{x_2^2}{12} + \left(\frac{x_1 + x_3}{2}\right)^2\right)\right), \qquad M = P \left(L + \frac{x_2}{2}\right), \qquad R = \sqrt{\frac{x_2^2}{4} + \frac{(x_1 + x_3)^2}{4}} \\
\tau_1 &= \frac{P}{\sqrt{2} x_1 x_2}, \qquad \tau_2 = \frac{M R}{J}, \qquad \tau(x) = \sqrt{\tau_1^2 + 2 \tau_1 \tau_2 \frac{x_2}{2 R} + \tau_2^2} \\
\sigma(x) &= \frac{6 P L}{x_4 x_3^2}, \qquad \delta(x) = \frac{4 P L^3}{E x_3^3 x_4}
\end{aligned}
$$

Subject to:

$$
\begin{aligned}
g_1(x) &= \tau(x) - \tau_{\max} \le 0 \\
g_2(x) &= \sigma(x) - \sigma_{\max} \le 0 \\
g_3(x) &= x_1 - x_4 \le 0 \\
g_4(x) &= 0.10471 x_1^2 + 0.04811 x_3 x_4 (14.0 + x_2) - 5.0 \le 0 \\
g_5(x) &= 0.125 - x_1 \le 0 \\
g_6(x) &= \delta(x) - \delta_{\max} \le 0 \\
g_7(x) &= P - P_c(x) \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Maximum bending stress $\sigma_{\max} = 30000$, applied load $P = 6000$, overhang length $L = 14$, maximum tip deflection $\delta_{\max} = 0.25$, Young's modulus $E = 30 \times 10^6$, maximum shear stress $\tau_{\max} = 13600$, and shear modulus $G = 12 \times 10^6$.
- **Published optimum:** $f(x^*) = 1.72486$ at $x^* = [0.205730, 3.470489, 9.036624, 0.205730]$.
- **Formulation notes:** See [Formulation Notes](../../formulations.md#changes-made).
