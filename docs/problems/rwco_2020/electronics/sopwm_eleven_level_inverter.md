# SOPWM for 11-Level Inverters

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models the synchronous optimal pulse-width modulation (SOPWM) control of an 11-level power inverter. The goal is to select $30$ quarter-wave symmetric switching angles (in degrees) to minimize the weighted harmonic distortion across $31$ odd non-triplen harmonic orders while maintaining the desired fundamental output voltage and strictly increasing switching angles.

- **Type:** Single-objective
- **Dimension:** $D = 30$
- **Constraints:** $m = 29$ inequalities, $p = 1$ equality

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{30}$ | Switching angles $\alpha_1, \dots, \alpha_{30}$ (degrees) | Continuous | $0.0$ | $90.0$ |

## Objective Function

Minimize:

$$
f(x) = \frac{1}{5} \sqrt{\sum_{j=1}^{31} w_j \left( \sum_{l=1}^{30} s_l \cos\left(\frac{\pi}{180} k_j x_l\right) \right)^2}
$$

where the normalized harmonic weights are

$$
w_j = \frac{1 / k_j^4}{\sum_{r=1}^{31} 1 / k_r^4}, \quad j = 1, \dots, 31
$$

and $k_j$ and $s_l$ are the harmonic orders and switching sign coefficients defined below.

## Constraints

Subject to:

$$
\begin{aligned}
g_i(x) &= x_i - x_{i+1} + 10^{-6} \le 0, \quad i = 1, \dots, 29 \\
h_1(x) &= \sum_{l=1}^{30} s_l \cos\left(\frac{\pi}{180} x_l\right) - 1.6665 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:**
  - Scaling factor: $0.2$ ($1/5$)
  - Modulation index: $m = 0.3333$, fundamental target $\text{RHS} = 5 \times 0.3333 = 1.6665$
  - Harmonic orders ($31$ odd non-triplen harmonics):
    $$k = (5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47, 49, 53, 55, 59, 61, 65, 67, 71, 73, 77, 79, 83, 85, 91, 95, 97)$$
  - Switching sign pattern:
    $$s = (1, -1, 1, 1, 1, -1, -1, -1, 1, 1, 1, 1, -1, -1, 1, -1, -1, -1, 1, 1, 1, 1, -1, 1, 1, -1, -1, 1, -1, -1)$$
- **Published optimum:** $f(x^*) = 0.0093$
