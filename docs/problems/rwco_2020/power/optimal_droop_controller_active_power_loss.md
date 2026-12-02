# Optimal Setting of Droop Controller for Minimization of Active Power Loss in Islanded Microgrids

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem extends the 38-bus islanded microgrid power-flow model by treating the active and reactive droop controller gains of five distributed generation (DG) units as decision variables. The goal is to tune the droop settings together with the network voltages and system frequency to minimize total net active power injection (active power loss) while satisfying nodal current-injection equalities.

- **Type:** Single-objective
- **Dimension:** $D = 86$
- **Constraints:** $m = 0$ inequalities, $p = 76$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{37}$ | Real part of bus voltage $\operatorname{Re}(V_b)$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{38}, \dots, x_{74}$ | Imaginary part of bus voltage $\operatorname{Im}(V_b)$ for $b = 2, \dots, 38$ | Continuous | $-1.0$ | $1.0$ |
| $x_{75}$ | System frequency droop variable $w$ | Continuous | $0.0$ | $2.0$ |
| $x_{76}$ | Reference-bus voltage magnitude parameter (with $V_1 = x_{76} + 10^{-5}$) | Continuous | $0.0$ | $2.0$ |
| $x_{77}, \dots, x_{81}$ | Active power droop gain $P_{c,b}$ at buses $b \in \{34, 35, 36, 37, 38\}$ | Continuous | $0.0$ | $500.0$ |
| $x_{82}, \dots, x_{86}$ | Reactive power droop gain $Q_{c,b}$ at buses $b \in \{34, 35, 36, 37, 38\}$ | Continuous | $0.0$ | $500.0$ |

## Objective Function

Let $w = x_{75}$, $V_1 = x_{76} + 10^{-5}$, $V_b = x_{b-1} + j\,x_{b+36}$ for $b = 2, \dots, 38$, and $P_{c,b} = Q_{c,b} = 0$ at non-DG buses. With the frequency-dependent admittance matrix $Y(w)$, current injections $I = Y(w) V$, and specified net injections

$$
P^{\text{sp}}_b = P_{c,b}(1 - w) - P^{\text{load}}_b(V), \qquad Q^{\text{sp}}_b = Q_{c,b}(1 - |V_b|) - Q^{\text{load}}_b(V)
$$

minimize total active power loss:

$$
f(x) = \sum_{b=1}^{38} P^{\text{sp}}_b
$$

## Constraints

Let $I^{\text{sp}}_b = \overline{(P^{\text{sp}}_b + j Q^{\text{sp}}_b)/V_b}$ for $b = 1, \dots, 38$, with voltage-dependent ZIP loads:

$$
P^{\text{load}}_b(V) = T^P_{b,1} \left(\frac{|V_b|}{T^P_{b,5}}\right)^{T^P_{b,6}}, \qquad Q^{\text{load}}_b(V) = T^Q_{b,1} \left(\frac{|V_b|}{T^Q_{b,5}}\right)^{T^Q_{b,6}}
$$

Subject to ($b = 1, \dots, 38$):

$$
\begin{aligned}
h_b(x) &= \operatorname{Re}(I_b) - \operatorname{Re}(I^{\text{sp}}_b) = 0 \\
h_{38+b}(x) &= \operatorname{Im}(I_b) - \operatorname{Im}(I^{\text{sp}}_b) = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:**
  - $38$-bus islanded microgrid; DG buses $\{34, 35, 36, 37, 38\}$; slack-bus voltage offset $10^{-5}$.
  - Microgrid line data and ZIP load parameter tables $T^P, T^Q$ from the CEC2020 power-system data tables.
- **Published optimum:** $f(x^*) = 0.0770$
