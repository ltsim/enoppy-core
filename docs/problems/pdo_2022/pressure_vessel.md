# Pressure Vessel Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A cylindrical pressure vessel capped at both ends by hemispherical heads is designed to store compressed gas. The objective is to minimize the total manufacturing cost (material, forming, and welding) subject to shell thickness, head thickness, internal volume, and vessel length constraints.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 4$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Shell thickness $T_s$ | Continuous | $0.0$ | $99.0$ |
| $x_2$ | Head thickness $T_h$ | Continuous | $0.0$ | $99.0$ |
| $x_3$ | Inner radius $R$ | Continuous | $10.0$ | $200.0$ |
| $x_4$ | Cylindrical section length $L$ | Continuous | $10.0$ | $200.0$ |

## Objective Function

Minimize:

$$
f(x) = 0.6224 x_3 x_1 x_4 + 1.7781 x_3^2 x_2 + 3.1611 x_1^2 x_4 + 19.8621 x_3 x_1^2
$$

## Constraints

Subject to:

$$
\begin{aligned}
g_1(x) &= -x_1 + 0.0193 x_3 \le 0 \\
g_2(x) &= -x_3 + 0.00954 x_3 \le 0 \\
g_3(x) &= -\pi x_2^2 x_4 - \frac{4}{3} \pi x_3^3 + 750 \times 1728 \le 0 \\
g_4(x) &= -240 + x_4 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Minimum required volume $750 \times 1728$; maximum cylindrical length $240$.
- **Published optimum:** Not reported in source.
