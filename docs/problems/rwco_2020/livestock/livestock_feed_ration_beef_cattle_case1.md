# Livestock Feed Ration - Beef Cattle (case 1)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem optimizes the daily feed ration composition across 59 feed ingredients for beef cattle (case 1) to minimize total feed cost while satisfying nutritional requirements on digestible protein, calcium, phosphorus, dry matter, non-digestible fraction, digestible energy, grain content, and a total intake balance.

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
g_1(x) &= -\mathrm{tdp} + 1.090 \le 0 \\
g_2(x) &= \mathrm{tdp} - 2.170 \le 0 \\
g_3(x) &= -\mathrm{ca} + 4.870 \le 0 \\
g_4(x) &= \mathrm{ca} - 5.200 \le 0 \\
g_5(x) &= -p_{\mathrm{content}} + 0.043 \le 0 \\
g_6(x) &= p_{\mathrm{content}} - 0.086 \le 0 \\
g_7(x) &= -\mathrm{dr} + 0.023 \le 0 \\
g_8(x) &= \mathrm{dr} - 0.046 \le 0 \\
g_9(x) &= -\mathrm{nd} + 0.295 \le 0 \\
g_{10}(x) &= \mathrm{nd} - 0.36 \le 0 \\
g_{11}(x) &= -\mathrm{de} + 0.3 \le 0 \\
g_{12}(x) &= \mathrm{de} - 0.4712 \le 0 \\
g_{13}(x) &= -\mathrm{grain} + 9.2 \le 0 \\
g_{14}(x) &= \mathrm{grain} - 11.5 \le 0 \\
h_1(x) &= P_2 \cdot x - 6.9 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Feed cost and nutrient coefficient matrix $P \in \mathbb{R}^{7 \times 59}$ from the `FunctionRM_feed.csv` data table; nutritional bounds $(\mathrm{tdp}_{\mathrm{lo}}, \mathrm{tdp}_{\mathrm{hi}}, \mathrm{ca}_{\mathrm{lo}}, \mathrm{ca}_{\mathrm{hi}}, p_{\mathrm{lo}}, p_{\mathrm{hi}}, \mathrm{dr}_{\mathrm{lo}}, \mathrm{dr}_{\mathrm{hi}}, \mathrm{nd}_{\mathrm{lo}}, \mathrm{nd}_{\mathrm{hi}}, \mathrm{de}_{\mathrm{lo}}, \mathrm{de}_{\mathrm{hi}}, \mathrm{grain}_{\mathrm{lo}}, \mathrm{grain}_{\mathrm{hi}}, \mathrm{eq\_rhs}) = (1.090, 2.170, 4.870, 5.200, 0.043, 0.086, 0.023, 0.046, 0.295, 0.36, 0.3, 0.4712, 9.2, 11.5, 6.9)$.
- **Published optimum:** $f(x^*) = 4550.8511$
