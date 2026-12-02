# Propane, Isobutane, n-Butane Nonsharp Separation

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models the optimal synthesis of a nonsharp distillation separation network for a ternary mixture of propane, isobutane, and n-butane. The objective is to minimize total annualized utility cost across two distillation columns while satisfying total and component material balances, split-fraction identities, and purity requirements.

- **Type:** Single-objective
- **Dimension:** $D = 48$
- **Constraints:** $m = 0$ inequalities, $p = 38$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, x_6, \dots, x_{12}, x_{16}, \dots, x_{20}$ | Stream flow rates (group 1) | Continuous | $0.0$ | $35.0$ |
| $x_2, x_3, x_5, x_{13}, x_{14}, x_{15}$ | Stream flow rates (group 2) | Continuous | $0.0$ | $90.0$ |
| $x_4$ | Bypass / product flow rate | Continuous | $0.0$ | $140.0$ |
| $x_{24}, x_{26}, x_{28}, x_{31}$ | Key component recovery / split fractions | Continuous | $0.849999$ | $1.0$ |
| $x_{25}, x_{27}, x_{29}, x_{32}, x_{35}, x_{37}$ | Component molar flow rates | Continuous | $0.0$ | $30.0$ |
| $x_{21}, x_{22}, x_{23}, x_{30}, x_{33}, x_{34}, x_{36}, x_{38}, \dots, x_{48}$ | Remaining split fractions and compositions | Continuous | $0.0$ | $1.0$ |

## Objective Function

Minimize:

$$
f(x) = C_{1,1} + \left(C_{2,1} + C_{3,1} x_{24} + C_{4,1} x_{28} + C_{5,1} x_{33} + C_{6,1} x_{34}\right) x_5 + C_{1,2} + \left(C_{2,2} + C_{3,2} x_{26} + C_{4,2} x_{31} + C_{5,2} x_{38} + C_{6,2} x_{39}\right) x_{13}
$$

## Constraints

Subject to:

$$
\begin{aligned}
h_1(x) &= x_1 + x_2 + x_3 + x_4 - 300.0 = 0 \\
h_2(x) &= x_6 - x_7 - x_8 = 0 \\
h_3(x) &= x_9 - x_{10} - x_{11} - x_{12} = 0 \\
h_4(x) &= x_{14} - x_{15} - x_{16} - x_{17} = 0 \\
h_5(x) &= x_{18} - x_{19} - x_{20} = 0 \\
h_6(x) &= x_6 x_{21} - x_{24} x_{25} = 0 \\
h_7(x) &= x_{14} x_{22} - x_{26} x_{27} = 0 \\
h_8(x) &= x_9 x_{23} - x_{28} x_{29} = 0 \\
h_9(x) &= x_{18} x_{30} - x_{31} x_{32} = 0 \\
h_{10}(x) &= x_{25} - x_5 x_{33} = 0 \\
h_{11}(x) &= x_{29} - x_5 x_{34} = 0 \\
h_{12}(x) &= x_{35} - x_5 x_{36} = 0 \\
h_{13}(x) &= x_{37} - x_{13} x_{38} = 0 \\
h_{14}(x) &= x_{27} - x_{13} x_{39} = 0 \\
h_{15}(x) &= x_{32} - x_{13} x_{40} = 0 \\
h_{16}(x) &= x_{25} - x_6 x_{21} - x_9 x_{41} = 0 \\
h_{17}(x) &= x_{29} - x_6 x_{42} - x_9 x_{23} = 0 \\
h_{18}(x) &= x_{35} - x_6 x_{43} - x_9 x_{44} = 0 \\
h_{19}(x) &= x_{37} - x_{14} x_{45} - x_{18} x_{46} = 0 \\
h_{20}(x) &= x_{27} - x_{14} x_{22} - x_{18} x_{47} = 0 \\
h_{21}(x) &= x_{32} - x_{14} x_{48} - x_{18} x_{30} = 0 \\
h_{22}(x) &= \frac{x_1}{3.0} + x_{15} x_{45} - x_{25} = 0 \\
h_{23}(x) &= \frac{x_1}{3.0} + x_{15} x_{22} - x_{29} = 0 \\
h_{24}(x) &= \frac{x_1}{3.0} + x_{15} x_{48} - x_{35} = 0 \\
h_{25}(x) &= \frac{x_2}{3.0} + x_{10} x_{41} - x_{37} = 0 \\
h_{26}(x) &= \frac{x_2}{3.0} + x_{10} x_{23} - x_{27} = 0 \\
h_{27}(x) &= \frac{x_2}{3.0} + x_{10} x_{44} - x_{32} = 0 \\
h_{28}(x) &= \frac{x_3}{3.0} + x_7 x_{21} + x_{11} x_{41} + x_{16} x_{45} + x_{19} x_{46} - 30.0 = 0 \\
h_{29}(x) &= \frac{x_3}{3.0} + x_7 x_{42} + x_{11} x_{23} + x_{16} x_{22} + x_{19} x_{47} - 50.0 = 0 \\
h_{30}(x) &= \frac{x_3}{3.0} + x_7 x_{43} + x_{11} x_{44} + x_{16} x_{48} + x_{19} x_{30} - 30.0 = 0 \\
h_{31}(x) &= x_{33} + x_{34} + x_{36} - 1.0 = 0 \\
h_{32}(x) &= x_{21} + x_{42} + x_{43} - 1.0 = 0 \\
h_{33}(x) &= x_{41} + x_{23} + x_{44} - 1.0 = 0 \\
h_{34}(x) &= x_{38} + x_{39} + x_{40} - 1.0 = 0 \\
h_{35}(x) &= x_{45} + x_{22} + x_{48} - 1.0 = 0 \\
h_{36}(x) &= x_{46} + x_{47} + x_{30} - 1.0 = 0 \\
h_{37}(x) &= x_{43} = 0 \\
h_{38}(x) &= x_{46} = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Utility-cost polynomial coefficient matrix $C \in \mathbb{R}^{6 \times 2}$:

$$
C = \begin{bmatrix}
0.23947 & 0.75835 \\
-0.0139904 & -0.0661588 \\
0.0093514 & 0.0338147 \\
0.0077308 & 0.0373349 \\
-0.0005719 & 0.0016371 \\
0.0042656 & 0.0288996
\end{bmatrix}
$$

  Equality constraints are folded as $|h_k(x)| - \varepsilon \le 0$ with $\varepsilon = 10^{-4}$.
- **Published optimum:** $f(x^*) = 1.8638$
