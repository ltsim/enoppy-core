# Gear Train Design Problem

**Source:** {cite}`ezugwu-2022`

## Problem Overview

A compound four-gear train is designed by selecting the integer tooth counts of its four meshing gears. The objective is to minimize the squared deviation between the realized gear ratio and the target ratio $1 / 6.931$.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** Unconstrained ($m = 0, p = 0$)

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Number of teeth on gear A ($n_A$) | Integer | $12$ | $60$ |
| $x_2$ | Number of teeth on gear B ($n_B$) | Integer | $12$ | $60$ |
| $x_3$ | Number of teeth on gear C ($n_C$) | Integer | $12$ | $60$ |
| $x_4$ | Number of teeth on gear D ($n_D$) | Integer | $12$ | $60$ |

Continuous candidate vectors in $[12, 60.99]^4$ are truncated to integers in $\{12, \dots, 60\}$ before evaluation.

## Objective Function

Minimize:

$$
f(x) = \left(\frac{1.0}{6.931} - \frac{x_3 x_2}{x_1 x_4}\right)^2
$$

## Constraints

None

## Constants and Published Baseline

- **Parameters:** Target transmission ratio $1 / 6.931$.
- **Published optimum:** Not reported in source.
