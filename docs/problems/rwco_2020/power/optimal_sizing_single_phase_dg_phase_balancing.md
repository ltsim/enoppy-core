# Optimal Sizing of Single Phase DG with Reactive Power Support for Phase Balancing at Main Transformer/Grid

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models a 30-bus unbalanced four-wire distribution network with single-phase distributed generation (DG) units capable of reactive power support. The objective is to size the active and reactive power outputs of five DG units to minimize the zero- and negative-sequence current imbalance at the main transformer/grid buses while satisfying AC power-flow current-injection and bus power-balance equalities.

- **Type:** Single-objective
- **Dimension:** $D = 118$
- **Constraints:** $m = 0$ inequalities, $p = 108$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{27}$ | Real part of bus voltage $\operatorname{Re}(V_b)$ for $b = 4, \dots, 30$ | Continuous | $-1.0$ | $1.0$ |
| $x_{28}, \dots, x_{54}$ | Imaginary part of bus voltage $\operatorname{Im}(V_b)$ for $b = 4, \dots, 30$ | Continuous | $-1.0$ | $1.0$ |
| $x_{55}, \dots, x_{81}$ | Specified active power injection $P^{\text{sp}}_b$ for $b = 4, \dots, 30$ | Continuous | $-1.0$ | $1.0$ |
| $x_{82}, \dots, x_{108}$ | Specified reactive power injection $Q^{\text{sp}}_b$ for $b = 4, \dots, 30$ | Continuous | $-1.0$ | $1.0$ |
| $x_{109}, \dots, x_{113}$ | DG active power output $P^{\text{DG}}_b$ at buses $b \in \{9, 16, 21, 24, 30\}$ | Continuous | $-1.0$ | $1.0$ |
| $x_{114}, \dots, x_{118}$ | DG reactive power output $Q^{\text{DG}}_b$ at buses $b \in \{9, 16, 21, 24, 30\}$ | Continuous | $-1.0$ | $1.0$ |

## Objective Function

Let the three-phase slack-bus voltages be $V_1 = 1$, $V_2 = e^{j 4\pi/3}$, and $V_3 = e^{j 2\pi/3}$, and let $V_b = x_{b-3} + j\,x_{b+24}$ for $b = 4, \dots, 30$. With network current injections $I = Y V$ where $Y = G + j B$ is the $30 \times 30$ bus admittance matrix, minimize:

$$
f(x) = |I_1 + I_2 + I_3| + \left|I_1 + e^{j 4\pi/3} I_2 + e^{j 2\pi/3} I_3\right|
$$

## Constraints

Let $P^{\text{sp}}_b = x_{51+b}$, $Q^{\text{sp}}_b = x_{78+b}$, and $I^{\text{sp}}_b = \overline{(P^{\text{sp}}_b + j Q^{\text{sp}}_b)/V_b}$ for $b = 4, \dots, 30$, with $P^{\text{DG}}_b = Q^{\text{DG}}_b = 0$ at non-DG buses.

Subject to ($b = 4, \dots, 30$):

$$
\begin{aligned}
h_{b-3}(x) &= \operatorname{Re}(I_b) - \operatorname{Re}(I^{\text{sp}}_b) = 0 \\
h_{24+b}(x) &= \operatorname{Im}(I_b) - \operatorname{Im}(I^{\text{sp}}_b) = 0 \\
h_{51+b}(x) &= P^{\text{sp}}_b - P^{\text{DG}}_b - P^{\text{load}}_b = 0 \\
h_{78+b}(x) &= Q^{\text{sp}}_b - Q^{\text{DG}}_b - Q^{\text{load}}_b = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:**
  - $30$-bus unbalanced four-wire network; DG candidate buses $\{9, 16, 21, 24, 30\}$.
  - Three-phase rotation factors: $e^{j 4\pi/3}$ and $e^{j 2\pi/3}$.
  - Bus admittance matrix $Y = G + j B$ and constant bus load vectors $P^{\text{load}}, Q^{\text{load}}$ from the CEC2020 power-system data tables.
- **Published optimum:** $f(x^*) = 0.0000$
