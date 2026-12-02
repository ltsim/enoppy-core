# Livestock Feed Ration - Beef Cattle (case 2)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem optimizes the daily feed ration composition across 59 feed ingredients for beef cattle (case 2) to minimize total feed cost while satisfying nutritional requirements on digestible protein, calcium, phosphorus, dry matter, non-digestible fraction, digestible energy, grain content, and a total intake balance.

- **Type:** Single-objective
- **Dimension:** $D = 59$
- **Constraints:** $m = 14$ inequalities, $p = 1$ equality

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{59}$ | Feed ingredient quantities $x_j$ | Continuous | $0.0$ | $10.0$ |

## Objective Function

Minimize:

$$
f(x) = P_1 \cdot x = \sum_{j=1}^{59} P_{1,j} x_j
$$

## Constraints

Let $P \in \mathbb{R}^{7 \times 59}$ denote the feed ingredient coefficient matrix (rows $P_1, \dots, P_7$), and define the intermediate nutritional quantities:

$$
\begin{aligned}
\mathrm{total} &= \sum_{j=1}^{59} x_j, &
\mathrm{tdp} &= P_5 \cdot x, &
\mathrm{ca} &= P_4 \cdot x, &
p_{\mathrm{content}} &= P_6 \cdot x, \\
\mathrm{dr} &= P_7 \cdot x, &
\mathrm{nd} &= \frac{\sum_{j=1}^{17} x_j}{\mathrm{total}}, &
\mathrm{de} &= \frac{P_3 \cdot x}{\mathrm{total}}, &
\mathrm{grain} &= \sum_{j=34}^{59} x_j.
\end{aligned}
$$

Subject to:

$$
\begin{aligned}
g_1(x) &= -\mathrm{tdp} + 1.280 \le 0 \\
g_2(x) &= \mathrm{tdp} - 2.560 \le 0 \\
g_3(x) &= -\mathrm{ca} + 7.300 \le 0 \\
g_4(x) &= \mathrm{ca} - 7.810 \le 0 \\
g_5(x) &= -p_{\mathrm{content}} + 0.005 \le 0 \\
g_6(x) &= p_{\mathrm{content}} - 0.094 \le 0 \\
g_7(x) &= -\mathrm{dr} + 0.031 \le 0 \\
g_8(x) &= \mathrm{dr} - 0.062 \le 0 \\
g_9(x) &= -\mathrm{nd} + 0.2 \le 0 \\
g_{10}(x) &= \mathrm{nd} - 0.24 \le 0 \\
g_{11}(x) &= -\mathrm{de} + 0.3 \le 0 \\
g_{12}(x) &= \mathrm{de} - 0.4 \le 0 \\
g_{13}(x) &= -\mathrm{grain} + 9.8 \le 0 \\
g_{14}(x) &= \mathrm{grain} - 16.4 \le 0 \\
h_1(x) &= P_2 \cdot x - 9.8 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Feed cost and nutrient coefficient matrix $P \in \mathbb{R}^{7 \times 59}$ from the `FunctionRM_feed.csv` data table; nutritional bounds $(\mathrm{tdp}_{\mathrm{lo}}, \mathrm{tdp}_{\mathrm{hi}}, \mathrm{ca}_{\mathrm{lo}}, \mathrm{ca}_{\mathrm{hi}}, p_{\mathrm{lo}}, p_{\mathrm{hi}}, \mathrm{dr}_{\mathrm{lo}}, \mathrm{dr}_{\mathrm{hi}}, \mathrm{nd}_{\mathrm{lo}}, \mathrm{nd}_{\mathrm{hi}}, \mathrm{de}_{\mathrm{lo}}, \mathrm{de}_{\mathrm{hi}}, \mathrm{grain}_{\mathrm{lo}}, \mathrm{grain}_{\mathrm{hi}}, \mathrm{eq\_rhs}) = (1.280, 2.560, 7.300, 7.810, 0.005, 0.094, 0.031, 0.062, 0.2, 0.24, 0.3, 0.4, 9.8, 16.4, 9.8)$.
- **Published optimum:** $f(x^*) = 3348.9821$
