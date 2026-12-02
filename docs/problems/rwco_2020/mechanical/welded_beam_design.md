# Welded Beam Design

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem minimizes the fabrication cost of a welded beam attached to a rigid support and carrying an end load, subject to five inequality constraints on shear stress, bending stress, geometric compatibility, end deflection, and buckling load.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 5$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Weld thickness ($h$) | Continuous | $0.125$ | $2$ |
| $x_2$ | Length of clamped bar ($l$) | Continuous | $0.1$ | $10$ |
| $x_3$ | Height of bar ($t$) | Continuous | $0.1$ | $10$ |
| $x_4$ | Thickness of bar ($b$) | Continuous | $0.1$ | $2$ |

## Objective Function

Minimize:

$$
f(x) = 1.10471 x_1^2 x_2 + 0.04811 x_3 x_4 (14 + x_2)
$$

## Constraints

Using the intermediate quantities:

$$
\begin{aligned}
P_c &= \frac{4.013 E \sqrt{x_3^2 x_4^6 / 30}}{L^2} \left(1 - \frac{x_3}{2 L} \sqrt{\frac{E}{4 G}}\right), \quad \sigma = \frac{6 P L}{x_4 x_3^2}, \quad \delta = \frac{6 P L^3}{E x_3^2 x_4} \\
J &= 2 \left(\sqrt{2} x_1 x_2 \left(\frac{x_2^2}{4} + \frac{(x_1 + x_3)^2}{4}\right)\right), \quad R = \sqrt{\frac{x_2^2}{4} + \frac{(x_1 + x_3)^2}{4}} \\
M &= P \left(L + \frac{x_2}{2}\right), \quad \tau'' = \frac{M R}{J}, \quad \tau' = \frac{P}{\sqrt{2} x_1 x_2}, \quad \tau = \sqrt{(\tau')^2 + 2 \tau' \tau'' \frac{x_2}{2 R} + (\tau'')^2}
\end{aligned}
$$

Subject to:

$$
\begin{aligned}
g_1(x) &= \tau - \tau_{\max} \le 0 \\
g_2(x) &= \sigma - \sigma_{\max} \le 0 \\
g_3(x) &= x_1 - x_4 \le 0 \\
g_4(x) &= \delta - \delta_{\max} \le 0 \\
g_5(x) &= P - P_c \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** $P = 6000$, $L = 14$, $\delta_{\max} = 0.25$, $E = 3.0 \times 10^7$, $G = 1.2 \times 10^7$, $\tau_{\max} = 13600$, $\sigma_{\max} = 30000$.
- **Published optimum:** $f(x^*) = 1.6702$
