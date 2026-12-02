# Optimal Power Flow (Active Power Loss and Fuel Cost)

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem formulates a combined economic and loss-minimization AC optimal power flow (OPF) on the IEEE 30-bus transmission system. The objective minimizes a weighted sum of total generator fuel cost and total active power loss while satisfying nodal current and power-balance equalities.

- **Type:** Single-objective
- **Dimension:** $D = 126$
- **Constraints:** $m = 0$ inequalities, $p = 116$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{29}$ | Real part of bus voltage $\operatorname{Re}(V_b)$ for $b = 2, \dots, 30$ | Continuous | $-1.0$ | $1.0$ |
| $x_{30}, \dots, x_{58}$ | Imaginary part of bus voltage $\operatorname{Im}(V_b)$ for $b = 2, \dots, 30$ | Continuous | $-1.0$ | $1.0$ |
| $x_{59}, \dots, x_{87}$ | Specified active power injection $P^{\text{sp}}_b$ for $b = 2, \dots, 30$ | Continuous | $-1.0$ | $1.0$ |
| $x_{88}, \dots, x_{116}$ | Specified reactive power injection $Q^{\text{sp}}_b$ for $b = 2, \dots, 30$ | Continuous | $-1.0$ | $1.0$ |
| $x_{117}, \dots, x_{121}$ | Generator active power $P^{\text{g}}_b$ at buses $b \in \{2, 13, 22, 23, 27\}$ | Continuous | $0.0$ | $1.0$ |
| $x_{122}, \dots, x_{126}$ | Generator reactive power $Q^{\text{g}}_b$ at buses $b \in \{2, 13, 22, 23, 27\}$ | Continuous | $0.0$ | $1.0$ |

## Objective Function

With slack-bus voltage $V_1 = 1.0$, $V_b = x_{b-1} + j\,x_{b+28}$ for $b = 2, \dots, 30$, current injections $I = Y V$, slack-bus generation $P^{\text{g}}_1 = \operatorname{Re}(V_1 \overline{I_1})$, and $P^{\text{g}}_b = 0$ at non-generator buses, minimize the weighted sum of fuel cost over $\mathcal{B}_{\text{fuel}} = \{1, 2, 13, 22, 23, 27\}$ and active power loss:

$$
f(x) = \sum_{k \in \mathcal{B}_{\text{fuel}}} \left(a_k + b_k P^{\text{g}}_k + c_k (P^{\text{g}}_k)^2\right) + 0.75 \sum_{b=1}^{30} \left(P^{\text{g}}_b - P^{\text{load}}_b\right)
$$

## Constraints

Let $P^{\text{sp}}_b = x_{57+b}$, $Q^{\text{sp}}_b = x_{86+b}$, and $I^{\text{sp}}_b = \overline{(P^{\text{sp}}_b + j Q^{\text{sp}}_b)/V_b}$ for $b = 2, \dots, 30$, with $P^{\text{g}}_b = Q^{\text{g}}_b = 0$ at non-generator buses.

Subject to ($b = 2, \dots, 30$):

$$
\begin{aligned}
h_{b-1}(x) &= \operatorname{Re}(I_b) - \operatorname{Re}(I^{\text{sp}}_b) = 0 \\
h_{28+b}(x) &= \operatorname{Im}(I_b) - \operatorname{Im}(I^{\text{sp}}_b) = 0 \\
h_{57+b}(x) &= P^{\text{sp}}_b - P^{\text{g}}_b + P^{\text{load}}_b = 0 \\
h_{86+b}(x) &= Q^{\text{sp}}_b - Q^{\text{g}}_b + Q^{\text{load}}_b = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:**
  - IEEE $30$-bus system; fuel-cost generator buses $\mathcal{B}_{\text{fuel}} = \{1, 2, 13, 22, 23, 27\}$; loss weight $0.75$.
  - Fuel cost coefficients ordered by $\mathcal{B}_{\text{fuel}}$:
    - $a = (0, 0, 0, 0, 0, 0)$
    - $b = (2.0, 1.75, 1.0, 3.25, 3.0, 3.0)$
    - $c = (0.02, 0.0175, 0.0625, 0.00834, 0.025, 0.0025)$
  - Bus admittance matrix $Y = G + j B$ and constant bus load vectors $P^{\text{load}}, Q^{\text{load}}$ from the CEC2020 power-system data tables.
- **Published optimum:** $f(x^*) = 2.7516$
