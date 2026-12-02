# Microgrid Power Flow (Islanded Case)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models steady-state power flow in a 38-bus islanded microgrid with droop-controlled distributed generation (DG) units and voltage-dependent ZIP loads. Because the microgrid operates without a grid connection, both the system frequency and the reference-bus voltage magnitude are decision variables, and the objective minimizes the sum of squared bus power mismatches subject to nodal current-injection equalities.

- **Type:** Single-objective
- **Dimension:** $D = 76$
- **Constraints:** $m = 0$ inequalities, $p = 76$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{37}$ | Real part of bus voltage $\operatorname{Re}(V_b)$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{38}, \dots, x_{74}$ | Imaginary part of bus voltage $\operatorname{Im}(V_b)$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{75}$ | System frequency droop variable $w$ | Continuous | $0.0$ | $2.0$ |
| $x_{76}$ | Reference-bus voltage magnitude parameter (with $V_1 = x_{76} + 10^{-5}$) | Continuous | $0.0$ | $2.0$ |

## Objective Function

Let $w = x_{75}$, $V_1 = x_{76} + 10^{-5}$, and $V_b = x_{b-1} + j\,x_{b+36}$ for $b = 2, \dots, 38$. With the frequency-dependent admittance matrix $Y(w)$ (line reactances scaled by $w$), current injections $I = Y(w) V$, and specified net injections

$$
P^{\text{sp}}_b = P_{c,b}(1 - w) - P^{\text{load}}_b(V), \qquad Q^{\text{sp}}_b = Q_{c,b}(1 - |V_b|) - Q^{\text{load}}_b(V)
$$

where the voltage-dependent ZIP loads are

$$
P^{\text{load}}_b(V) = T^P_{b,1} \left(\frac{|V_b|}{T^P_{b,5}}\right)^{T^P_{b,6}}, \qquad Q^{\text{load}}_b(V) = T^Q_{b,1} \left(\frac{|V_b|}{T^Q_{b,5}}\right)^{T^Q_{b,6}}
$$

minimize the sum of squared active and reactive power mismatches across all buses:

$$
f(x) = \sum_{b=1}^{38} (\Delta P_b)^2 + \sum_{b=1}^{38} (\Delta Q_b)^2
$$

where

$$
\begin{aligned}
\Delta P_b &= P^{\text{sp}}_b - \left(\operatorname{Re}(V_b)\operatorname{Re}(I_b) + \operatorname{Im}(V_b)\operatorname{Im}(I_b)\right) \\
\Delta Q_b &= Q^{\text{sp}}_b - \left(\operatorname{Im}(V_b)\operatorname{Re}(I_b) - \operatorname{Re}(V_b)\operatorname{Im}(I_b)\right)
\end{aligned}
$$

## Constraints

Let $I^{\text{sp}}_b = \overline{(P^{\text{sp}}_b + j Q^{\text{sp}}_b)/V_b}$ for $b = 1, \dots, 38$.

Subject to ($b = 1, \dots, 38$):

$$
\begin{aligned}
h_b(x) &= \operatorname{Re}(I_b) - \operatorname{Re}(I^{\text{sp}}_b) = 0 \\
h_{38+b}(x) &= \operatorname{Im}(I_b) - \operatorname{Im}(I^{\text{sp}}_b) = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:**
  - $38$-bus microgrid; DG buses $\{34, 35, 36, 37, 38\}$ with fixed droop gains ($P_{c,b} = Q_{c,b} = 0$ elsewhere):
    - $P_c = (1/0.005102,\; 1/0.001502,\; 1/0.004506,\; 1/0.002253,\; 1/0.002253)$
    - $Q_c = (1/0.05,\; 1/0.03,\; 1/0.05,\; 1/0.01,\; 1/0.1)$
  - Slack-bus voltage offset: $10^{-5}$.
  - Microgrid line data and ZIP load parameter tables $T^P, T^Q$ from the CEC2020 power-system data tables.
- **Published optimum:** $f(x^*) = 0.0000$
