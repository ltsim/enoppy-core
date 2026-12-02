# Tension/Compression Spring Design (Case 2)

**Source:** {cite}`kumar-2020`

## Problem Overview

This mixed-discrete mechanical design problem minimizes the volume of a helical tension/compression spring. Three design variables govern the integer number of active coils, the continuous mean coil diameter, and a discrete wire diameter selected from a 42-entry gauge table, subject to shear stress, free-length, geometry, and deflection constraints.

- **Type:** Single-objective
- **Dimension:** $D = 3$
- **Constraints:** $m = 8$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

Variable $x_1$ is rounded to the nearest integer (round-half-to-even). The third variable is rounded to the nearest integer, clamped to $\{1, \dots, 42\}$, and used as a 1-based index into the wire-diameter table $\mathcal{D}$ to obtain $x_3$.

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Number of active coils ($N_a$) | Integer | $0.51$ | $70.49$ |
| $x_2$ | Mean coil diameter ($D_c$) | Continuous | $0.6$ | $3.0$ |
| $x_{3,\text{idx}}$ | 1-based index into wire-diameter table $\mathcal{D}$ giving $x_3$ | Discrete | $0.51$ | $42.49$ |

## Objective Function

Minimize (with non-finite values sanitized to $10^4$):

$$
f(x) = \frac{\pi^2 x_2 x_3^2 (x_1 + 2)}{4}
$$

## Constraints

With intermediate quantities

$$
c_f = \frac{4 x_2 / x_3 - 1}{4 x_2 / x_3 - 4} + \frac{0.615 x_3}{x_2}, \qquad K = \frac{11.5 \times 10^6 x_3^4}{8 x_1 x_2^3}, \qquad l_f = \frac{1000}{K} + 1.05(x_1 + 2)x_3, \qquad \sigma_p = \frac{300}{K}
$$

subject to (with non-finite values sanitized to $10^4$):

$$
\begin{aligned}
g_1(x) &= \frac{8000 c_f x_2}{\pi x_3^3} - 189000 \le 0 \\
g_2(x) &= l_f - 14 \le 0 \\
g_3(x) &= 0.2 - x_3 \le 0 \\
g_4(x) &= x_2 - 3 \le 0 \\
g_5(x) &= 3 - \frac{x_2}{x_3} \le 0 \\
g_6(x) &= \sigma_p - 6 \le 0 \\
g_7(x) &= \sigma_p + \frac{700}{K} + 1.05(x_1 + 2)x_3 - l_f \le 0 \\
g_8(x) &= 1.25 - \frac{700}{K} \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** 42-entry wire-diameter table $\mathcal{D} = [0.009, 0.0095, 0.0104, 0.0118, 0.0128, 0.0132, 0.014, 0.015, 0.0162, 0.0173, 0.018, 0.02, 0.023, 0.025, 0.028, 0.032, 0.035, 0.041, 0.047, 0.054, 0.063, 0.072, 0.08, 0.092, 0.0105, 0.12, 0.135, 0.148, 0.162, 0.177, 0.192, 0.207, 0.225, 0.244, 0.263, 0.283, 0.307, 0.331, 0.362, 0.394, 0.4375, 0.5]$ (retaining `0.0105` at 1-based index 25 verbatim from the source).
- **Published optimum:** $f(x^*) = 2.6139$
