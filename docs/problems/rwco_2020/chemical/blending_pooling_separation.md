# Blending-Pooling-Separation Problem

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem models an integrated blending, pooling, and separation network with recycle streams and bilinear component-mass balances. The objective is to minimize total operating cost subject to overall and component material balances, splitter ratios, and zero-flow specifications.

- **Type:** Single-objective
- **Dimension:** $D = 38$
- **Constraints:** $m = 0$ inequalities, $p = 32$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, x_3, x_5, x_6, x_8, x_9, x_{10}, x_{13}, x_{14}, x_{16}, x_{18}, x_{20}$ | Process stream flow rates (group 1) | Continuous | $0.0$ | $90.0$ |
| $x_2, x_4, x_7, x_{11}, x_{12}, x_{15}, x_{17}, x_{19}$ | Process stream flow rates (group 2) | Continuous | $0.0$ | $150.0$ |
| $x_{21}, x_{23}, x_{24}, x_{25}, x_{27}, x_{28}$ | Component mass fractions (group 1) | Continuous | $0.0$ | $1.0$ |
| $x_{22}, x_{32}, x_{34}, x_{35}, x_{37}, x_{38}$ | Component mass fractions (group 2) | Continuous | $0.0$ | $1.2$ |
| $x_{26}, x_{29}, x_{30}, x_{31}, x_{33}, x_{36}$ | Component mass fractions (group 3) | Continuous | $0.0$ | $0.5$ |

## Objective Function

Minimize:

$$
f(x) = 0.9979 + 0.00432 x_5 + 0.01517 x_{13}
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
h_6(x) &= x_5 x_{21} - x_6 x_{22} - x_9 x_{23} = 0 \\
h_7(x) &= x_5 x_{24} - x_6 x_{25} - x_9 x_{26} = 0 \\
h_8(x) &= x_5 x_{27} - x_6 x_{28} - x_9 x_{29} = 0 \\
h_9(x) &= x_{13} x_{30} - x_{14} x_{31} - x_{18} x_{32} = 0 \\
h_{10}(x) &= x_{13} x_{33} - x_{14} x_{34} - x_{18} x_{35} = 0 \\
h_{11}(x) &= x_{13} x_{36} - x_{14} x_{37} - x_{18} x_{38} = 0 \\
h_{12}(x) &= \frac{x_1}{3.0} + x_{15} x_{31} - x_5 x_{21} = 0 \\
h_{13}(x) &= \frac{x_1}{3.0} + x_{15} x_{34} - x_5 x_{24} = 0 \\
h_{14}(x) &= \frac{x_1}{3.0} + x_{15} x_{37} - x_5 x_{27} = 0 \\
h_{15}(x) &= \frac{x_2}{3.0} + x_{10} x_{23} - x_{13} x_{30} = 0 \\
h_{16}(x) &= \frac{x_2}{3.0} + x_{10} x_{26} - x_{13} x_{33} = 0 \\
h_{17}(x) &= \frac{x_2}{3.0} + x_{10} x_{29} - x_{13} x_{36} = 0 \\
h_{18}(x) &= \frac{x_3}{3.0} + x_7 x_{22} + x_{11} x_{23} + x_{16} x_{31} + x_{19} x_{32} - 30.0 = 0 \\
h_{19}(x) &= \frac{x_3}{3.0} + x_7 x_{25} + x_{11} x_{26} + x_{16} x_{34} + x_{19} x_{35} - 50.0 = 0 \\
h_{20}(x) &= \frac{x_3}{3.0} + x_7 x_{28} + x_{11} x_{29} + x_{16} x_{37} + x_{19} x_{38} - 30.0 = 0 \\
h_{21}(x) &= x_{21} + x_{24} + x_{27} - 1.0 = 0 \\
h_{22}(x) &= x_{22} + x_{25} + x_{28} - 1.0 = 0 \\
h_{23}(x) &= x_{23} + x_{26} + x_{29} - 1.0 = 0 \\
h_{24}(x) &= x_{30} + x_{33} + x_{36} - 1.0 = 0 \\
h_{25}(x) &= x_{31} + x_{34} + x_{37} - 1.0 = 0 \\
h_{26}(x) &= x_{32} + x_{35} + x_{38} - 1.0 = 0 \\
h_{27}(x) &= x_{25} = 0 \\
h_{28}(x) &= x_{28} = 0 \\
h_{29}(x) &= x_{23} = 0 \\
h_{30}(x) &= x_{37} = 0 \\
h_{31}(x) &= x_{32} = 0 \\
h_{32}(x) &= x_{35} = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Variable upper bounds are grouped as listed in the Decision Variables table; equality constraints are folded as $|h_k(x)| - \varepsilon \le 0$ with $\varepsilon = 10^{-4}$.
- **Published optimum:** $f(x^*) = 1.5670$
