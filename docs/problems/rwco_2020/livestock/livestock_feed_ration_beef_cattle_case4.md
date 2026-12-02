# Livestock Feed Ration - Beef Cattle (case 4)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem optimizes the daily feed ration composition across 59 feed ingredients for beef cattle (case 4) to minimize total feed cost while satisfying nutritional requirements on digestible protein, calcium, phosphorus, dry matter, non-digestible fraction, digestible energy, grain content, and a total intake balance.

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
g_1(x) &= -\mathrm{tdp} + 0.56 \le 0 \\
g_2(x) &= \mathrm{tdp} - 1.12 \le 0 \\
g_3(x) &= -\mathrm{ca} + 3.23 \le 0 \\
g_4(x) &= \mathrm{ca} - 3.46 \le 0 \\
g_5(x) &= -p_{\mathrm{content}} + 0.018 \le 0 \\
g_6(x) &= p_{\mathrm{content}} - 0.036 \le 0 \\
g_7(x) &= -\mathrm{dr} + 0.0116 \le 0 \\
g_8(x) &= \mathrm{dr} - 0.040 \le 0 \\
g_9(x) &= -\mathrm{nd} + 0.25 \le 0 \\
g_{10}(x) &= \mathrm{nd} - 0.9 \le 0 \\
g_{11}(x) &= -\mathrm{de} + 0.3 \le 0 \\
g_{12}(x) &= \mathrm{de} - 0.4384 \le 0 \\
g_{13}(x) &= -\mathrm{grain} + 7.470 \le 0 \\
g_{14}(x) &= \mathrm{grain} - 9.340 \le 0 \\
h_1(x) &= P_2 \cdot x - 5.6 = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Feed cost and nutrient coefficient matrix $P \in \mathbb{R}^{7 \times 59}$ from the `FunctionRM_feed.csv` data table; nutritional bounds $(\mathrm{tdp}_{\mathrm{lo}}, \mathrm{tdp}_{\mathrm{hi}}, \mathrm{ca}_{\mathrm{lo}}, \mathrm{ca}_{\mathrm{hi}}, p_{\mathrm{lo}}, p_{\mathrm{hi}}, \mathrm{dr}_{\mathrm{lo}}, \mathrm{dr}_{\mathrm{hi}}, \mathrm{nd}_{\mathrm{lo}}, \mathrm{nd}_{\mathrm{hi}}, \mathrm{de}_{\mathrm{lo}}, \mathrm{de}_{\mathrm{hi}}, \mathrm{grain}_{\mathrm{lo}}, \mathrm{grain}_{\mathrm{hi}}, \mathrm{eq\_rhs}) = (0.56, 1.12, 3.23, 3.46, 0.018, 0.036, 0.0116, 0.040, 0.25, 0.9, 0.3, 0.4384, 7.470, 9.340, 5.6)$.
- **Published optimum:** $f(x^*) = 4240.5483$
