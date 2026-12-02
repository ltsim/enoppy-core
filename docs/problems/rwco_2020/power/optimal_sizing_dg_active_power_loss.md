# Optimal Sizing of Distributed Generation for Active Power Loss Minimization

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models a 38-bus radial distribution network with voltage-dependent ZIP loads and five distributed generation (DG) units operating at unity power factor. The goal is to determine the bus voltages, specified power injections, and DG active power outputs to minimize total active power loss across the network while satisfying AC power-flow equations.

- **Type:** Single-objective
- **Dimension:** $D = 153$
- **Constraints:** $m = 0$ inequalities, $p = 148$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{37}$ | Real part of bus voltage $\operatorname{Re}(V_b)$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{38}, \dots, x_{74}$ | Imaginary part of bus voltage $\operatorname{Im}(V_b)$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{75}, \dots, x_{111}$ | Specified active power injection $P^{\text{sp}}_b$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{112}, \dots, x_{148}$ | Specified reactive power injection $Q^{\text{sp}}_b$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{149}, \dots, x_{153}$ | DG active power output $P^{\text{DG}}_b$ at buses $b \in \{34, 35, 36, 37, 38\}$ | Continuous | $-1.0$ | $1.0$ |

## Objective Function

With slack-bus voltage $V_1 = 1.0$, $V_b = x_{b-1} + j\,x_{b+36}$ for $b = 2, \dots, 38$, $P^{\text{sp}}_b = x_{73+b}$, and current injections $I = Y V$, minimize total active power loss:

$$
f(x) = \operatorname{Re}(V_1 \overline{I_1}) + \sum_{b=2}^{38} P^{\text{sp}}_b
$$

## Constraints

Let $Q^{\text{sp}}_b = x_{110+b}$ and $I^{\text{sp}}_b = \overline{(P^{\text{sp}}_b + j Q^{\text{sp}}_b)/V_b}$ for $b = 2, \dots, 38$, with $P^{\text{DG}}_b = 0$ at non-DG buses and voltage-dependent ZIP loads:

$$
P^{\text{load}}_b(V) = T^P_{b,1} \left(\frac{|V_b|}{T^P_{b,5}}\right)^{T^P_{b,6}}, \qquad Q^{\text{load}}_b(V) = T^Q_{b,1} \left(\frac{|V_b|}{T^Q_{b,5}}\right)^{T^Q_{b,6}}
$$

Subject to ($b = 2, \dots, 38$):

$$
\begin{aligned}
h_{b-1}(x) &= \operatorname{Re}(I_b) - \operatorname{Re}(I^{\text{sp}}_b) = 0 \\
h_{36+b}(x) &= \operatorname{Im}(I_b) - \operatorname{Im}(I^{\text{sp}}_b) = 0 \\
h_{73+b}(x) &= P^{\text{sp}}_b - P^{\text{DG}}_b + P^{\text{load}}_b(V) = 0 \\
h_{110+b}(x) &= Q^{\text{sp}}_b + Q^{\text{load}}_b(V) = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:**
  - $38$-bus radial distribution network; DG buses $\{34, 35, 36, 37, 38\}$ with $Q^{\text{DG}}_b = 0$ everywhere.
  - Bus admittance matrix $Y = G + j B$ and ZIP load parameter tables $T^P, T^Q$ from the CEC2020 power-system data tables.
- **Published optimum:** $f(x^*) = 0.0800$
