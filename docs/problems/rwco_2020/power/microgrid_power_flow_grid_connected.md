# Microgrid Power Flow (Grid-Connected Case)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models steady-state power flow in a 38-bus grid-connected microgrid with fixed distributed generation (DG) dispatches and voltage-dependent ZIP loads. With the slack-bus voltage fixed by the main grid, the objective minimizes the sum of squared active and reactive power mismatches at the remaining 37 buses subject to nodal current-injection equalities.

- **Type:** Single-objective
- **Dimension:** $D = 74$
- **Constraints:** $m = 0$ inequalities, $p = 74$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{37}$ | Real part of bus voltage $\operatorname{Re}(V_b)$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{38}, \dots, x_{74}$ | Imaginary part of bus voltage $\operatorname{Im}(V_b)$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |

## Objective Function

With slack-bus voltage $V_1 = 1.0$, $V_b = x_{b-1} + j\,x_{b+36}$ for $b = 2, \dots, 38$, current injections $I = Y V$, and specified net injections

$$
P^{\text{sp}}_b = P^{\text{DG}}_b - P^{\text{load}}_b(V), \qquad Q^{\text{sp}}_b = Q^{\text{DG}}_b - Q^{\text{load}}_b(V)
$$

where the voltage-dependent ZIP loads are

$$
P^{\text{load}}_b(V) = T^P_{b,1} \left(\frac{|V_b|}{T^P_{b,5}}\right)^{T^P_{b,6}}, \qquad Q^{\text{load}}_b(V) = T^Q_{b,1} \left(\frac{|V_b|}{T^Q_{b,5}}\right)^{T^Q_{b,6}}
$$

minimize the sum of squared active and reactive power mismatches across buses $b = 2, \dots, 38$:

$$
f(x) = \sum_{b=2}^{38} (\Delta P_b)^2 + \sum_{b=2}^{38} (\Delta Q_b)^2
$$

where

$$
\begin{aligned}
\Delta P_b &= P^{\text{sp}}_b - \left(\operatorname{Re}(V_b)\operatorname{Re}(I_b) + \operatorname{Im}(V_b)\operatorname{Im}(I_b)\right) \\
\Delta Q_b &= Q^{\text{sp}}_b - \left(\operatorname{Im}(V_b)\operatorname{Re}(I_b) - \operatorname{Re}(V_b)\operatorname{Im}(I_b)\right)
\end{aligned}
$$

## Constraints

Let $I^{\text{sp}}_b = \overline{(P^{\text{sp}}_b + j Q^{\text{sp}}_b)/V_b}$ for $b = 2, \dots, 38$.

Subject to ($b = 2, \dots, 38$):

$$
\begin{aligned}
h_{b-1}(x) &= \operatorname{Re}(I_b) - \operatorname{Re}(I^{\text{sp}}_b) = 0 \\
h_{36+b}(x) &= \operatorname{Im}(I_b) - \operatorname{Im}(I^{\text{sp}}_b) = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:**
  - $38$-bus microgrid; DG buses $\{34, 35, 36, 37, 38\}$ with fixed dispatches $P^{\text{DG}}_b = 0.2$ and $Q^{\text{DG}}_b = 0.18$ ($0$ elsewhere).
  - Bus admittance matrix $Y = G + j B$ and ZIP load parameter tables $T^P, T^Q$ from the CEC2020 power-system data tables.
- **Published optimum:** $f(x^*) = 0.0000$
