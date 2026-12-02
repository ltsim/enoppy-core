# Water Resource Management Problem

**Source:** {cite}`luo-2023`

## Problem Overview

This problem models the optimal planning of an urban water supply and drainage network. The goal is to simultaneously minimize five cost objectives—drainage network cost, storage facility cost, treatment facility cost, expected flood damage cost, and expected economic loss—subject to hydraulic and capacity constraints.

- **Type:** Multi-objective ($M = 5$)
- **Dimension:** $D = 3$
- **Constraints:** $m = 7$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Local detention storage capacity | Continuous | $0.01$ | $0.45$ |
| $x_2$ | Maximum treatment rate | Continuous | $0.01$ | $0.1$ |
| $x_3$ | Maximum allowable overflow rate | Continuous | $0.01$ | $0.1$ |

## Objective Functions

Minimize:

$$
\begin{aligned}
f_1(x) &= 106780.37 (x_2 + x_3) + 61704.67 \\
f_2(x) &= 3000 x_1 \\
f_3(x) &= \frac{30570 \cdot 2289 x_2}{(0.06 \cdot 2289)^{0.65}} \\
f_4(x) &= 250 \cdot 2289 \exp(2.74 - 39.75 x_2 + 9.9 x_3) \\
f_5(x) &= 25 \left(\frac{1.39}{x_1 x_2} + 4940 x_3 - 80\right)
\end{aligned}
$$

## Constraints

Using $t = x_1 x_2$, subject to:

$$
\begin{aligned}
g_1(x) &= 4.94 x_3 + \frac{0.00139}{t} - 1.08 \le 0 \\
g_2(x) &= 1.082 x_3 + \frac{0.000306}{t} - 1.0986 \le 0 \\
g_3(x) &= 49408.24 x_3 + \frac{12.307}{t} - 54051.02 \le 0 \\
g_4(x) &= 8046.33 x_3 + \frac{2.098}{t} - 16696.71 \le 0 \\
g_5(x) &= 7883.39 x_3 + \frac{2.138}{t} - 10705.04 \le 0 \\
g_6(x) &= 1721.26 x_3 + 0.417 t - 2136.54 \le 0 \\
g_7(x) &= 631.13 x_3 + \frac{0.164}{t} - 604.48 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** All empirical constants and coefficients are inline in the objective and constraint expressions above.
- **Published optimum:** Not reported in source.
- **Formulation notes:** Constraint $g_3(x)$ subtracts $54051.02$, whereas the authors' code subtracts $45948.98$. See [Formulation Notes](../../formulations.md#open-discrepancies).
