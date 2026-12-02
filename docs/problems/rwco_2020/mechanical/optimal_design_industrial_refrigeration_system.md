# Optimal Design of Industrial Refrigeration System

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem models the optimal design of an industrial refrigeration system, minimizing system cost over fourteen continuous design variables subject to fifteen nonlinear thermodynamic and geometric inequality constraints.

- **Type:** Single-objective
- **Dimension:** $D = 14$
- **Constraints:** $m = 15$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{14}$ | Refrigeration system design variables | Continuous | $0.001$ | $5.0$ |

## Objective Function

Minimize:

$$
\begin{aligned}
f(x) &= 63098.88 x_2 x_4 x_{12} + 5441.5 x_2^2 x_{12} + 115055.5 x_2^{1.664} x_6 + 6172.27 x_2^2 x_6 \\
     &\quad + 63098.88 x_1 x_3 x_{11} + 5441.5 x_1^2 x_{11} + 115055.5 x_1^{1.664} x_5 + 6172.27 x_1^2 x_5 \\
     &\quad + 140.53 x_1 x_{11} + 281.29 x_3 x_{11} + 70.26 x_1^2 + 281.29 x_1 x_3 + 281.29 x_3^2 \\
     &\quad + 14437 x_8^{1.8812} x_{12}^{0.3424} x_{10} x_{14}^{-1} x_1^2 x_7 x_9^{-1} + 20470.2 x_7^{2.893} x_{11}^{0.316} x_1^2
\end{aligned}
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= 1.524 x_7^{-1} - 1 \le 0 \\
g_2(x) &= 1.524 x_8^{-1} - 1 \le 0 \\
g_3(x) &= 0.07789 x_1 - 2 x_7^{-1} x_9 - 1 \le 0 \\
g_4(x) &= 7.05305 x_9^{-1} x_1^2 x_{10} x_8^{-1} x_2^{-1} x_{14}^{-1} - 1 \le 0 \\
g_5(x) &= \frac{0.0833 x_{14}}{x_{13}} - 1 \le 0 \\
g_6(x) &= 0.04771 x_{10} x_8^{1.8812} x_{12}^{0.3424} - 1 \le 0 \\
g_7(x) &= 0.0488 x_9 x_7^{1.893} x_{11}^{0.316} - 1 \le 0 \\
g_8(x) &= \frac{0.0099 x_1}{x_3} - 1 \le 0 \\
g_9(x) &= \frac{0.0193 x_2}{x_4} - 1 \le 0 \\
g_{10}(x) &= \frac{0.0298 x_1}{x_5} - 1 \le 0 \\
g_{11}(x) &= \frac{47.136 x_2^{0.333} x_{12}}{x_{10}} - 1.333 x_8 x_{13}^{2.1195} + \frac{62.08 x_{13}^{2.1195} x_8^{0.2}}{x_{12} x_{10}} - 1 \le 0 \\
g_{12}(x) &= \frac{0.056 x_2}{x_6} - 1 \le 0 \\
g_{13}(x) &= \frac{2}{x_9} - 1 \le 0 \\
g_{14}(x) &= \frac{2}{x_{10}} - 1 \le 0 \\
g_{15}(x) &= \frac{x_{12}}{x_{11}} - 1 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All numeric coefficients are inline in the objective and constraint expressions.
- **Published optimum:** $f(x^*) = 0.0322$
