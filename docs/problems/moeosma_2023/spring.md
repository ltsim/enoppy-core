# Spring Design Problem

**Source:** {cite}`luo-2023`

## Problem Overview

This problem models the design of a helical compression spring made from standard-gauge wire. The goal is to simultaneously minimize spring volume and maximum shear stress subject to volume, stress, free-length, geometric, and deflection constraints.

- **Type:** Multi-objective ($M = 2$)
- **Dimension:** $D = 3$
- **Constraints:** $m = 8$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

The first variable $x_1$ is truncated ($\lfloor x_1 \rfloor$) to index the sorted 42-element wire diameter table to obtain $d$, and the number of coils $x_3$ is truncated ($\lfloor x_3 \rfloor$) to an integer $N$.

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Index into sorted wire diameter table ($d$) | Discrete | $0$ | $41.99$ |
| $x_2$ | $D$, mean coil diameter | Continuous | $1.0$ | $30.0$ |
| $x_3$ | $N$, number of active coils | Integer | $1$ | $32$ |

## Objective Functions

Using the decoded wire diameter $d$, mean coil diameter $D$, and coil count $N$, let the spring index and Wahl stress-correction factor be:

$$
\begin{aligned}
C &= \frac{D}{d} \\
c_f &= \frac{4C - 1}{4C - 4} + \frac{0.615}{C}
\end{aligned}
$$

Minimize:

$$
\begin{aligned}
f_1(x) &= 0.25 \pi^2 d^2 D (N + 2) \\
f_2(x) &= \frac{8000 c_f D}{\pi d^3}
\end{aligned}
$$

## Constraints

Using spring stiffness $K = \frac{G d^4}{8 N D^3}$ and free length $l_f = 1.05 d (N + 2) + \frac{1000}{K}$, subject to:

$$
\begin{aligned}
g_1(x) &= 0.25 \pi^2 d^2 D (N + 2) - 30 \le 0 \\
g_2(x) &= f_2(x) - 189000 \le 0 \\
g_3(x) &= l_f - 14 \le 0 \\
g_4(x) &= 0.2 - d \le 0 \\
g_5(x) &= d + D - 3 \le 0 \\
g_6(x) &= 3 - C \le 0 \\
g_7(x) &= \frac{300}{K} - 6 \le 0 \\
g_8(x) &= 1.25 - \frac{700}{K} \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Shear modulus $G = 11.5 \times 10^6$; sorted 42-element wire diameter table (in inches): $(0.009, 0.0095, 0.0104, 0.0105, 0.0118, 0.0128, 0.0132, 0.014, 0.015, 0.0162, 0.0173, 0.018, 0.02, 0.023, 0.025, 0.028, 0.032, 0.035, 0.041, 0.047, 0.054, 0.063, 0.072, 0.08, 0.092, 0.12, 0.135, 0.148, 0.162, 0.177, 0.192, 0.207, 0.225, 0.244, 0.263, 0.283, 0.307, 0.331, 0.362, 0.394, 0.4375, 0.5)$.
- **Published optimum:** Not reported in source.
- **Formulation notes:** The wire diameter table is sorted ascending and indices are truncated, whereas the authors' code indexes an unsorted list and rounds. The entry $0.0105$ is kept as in the authors' code. See [Formulation Notes](../../formulations.md#open-discrepancies) and [Kept as Published](../../formulations.md#kept-as-published).
