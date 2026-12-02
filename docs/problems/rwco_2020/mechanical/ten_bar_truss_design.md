# 10-Bar Truss Design

**Source:** {cite}`kumar-2020`

## Problem Overview

This structural optimization problem minimizes the total mass of a planar 10-bar truss structure subject to lower bounds on its first three natural frequencies. The 10 continuous decision variables represent the cross-sectional areas of the individual truss bars.

- **Type:** Single-objective
- **Dimension:** $D = 10$
- **Constraints:** $m = 3$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{10}$ | Cross-sectional area $A_i$ of bar $i$ ($\text{m}^2$) | Continuous | $6.45 \times 10^{-5}$ | $0.005$ |

## Objective Function

Minimize the total structural mass:

$$
f(x) = \sum_{i=1}^{10} \rho L_i A_i
$$

where $L_i$ is the Euclidean length of bar $i$ determined from the node coordinates and element connectivity.

## Constraints

Assemble the 2-D global stiffness matrix $K(A)$ and global mass matrix $M(A) + 454.0 \, I_{12}$, remove the constrained degrees of freedom at nodes 5 and 6 (DOFs 9–12 in 1-based indexing) to obtain the reduced matrices $K_f$ and $M_f$, and solve the generalized eigenvalue problem $K_f \phi = \omega^2 M_f \phi$ for the three smallest eigenvalues $\omega_1^2 \le \omega_2^2 \le \omega_3^2$. With natural frequencies $f_k = \frac{\sqrt{|\omega_k^2|}}{2\pi}$ ($\text{Hz}$), the problem is subject to:

$$
\begin{aligned}
g_1(x) &= \frac{7.0}{f_1} - 1.0 \le 0 \\
g_2(x) &= \frac{15.0}{f_2} - 1.0 \le 0 \\
g_3(x) &= \frac{20.0}{f_3} - 1.0 \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Young's modulus $E = 6.98 \times 10^{10}\text{ N/m}^2$, material density $\rho = 2770.0\text{ kg/m}^3$, non-structural mass $454.0\text{ kg}$ per free DOF, frequency limits $(7.0, 15.0, 20.0)\text{ Hz}$, node coordinates in meters $(18.288, 9.144)$, $(18.288, 0.0)$, $(9.144, 9.144)$, $(9.144, 0.0)$, $(0.0, 9.144)$, $(0.0, 0.0)$, and 1-based element connectivity $(3,5)$, $(1,3)$, $(4,6)$, $(2,4)$, $(3,4)$, $(1,2)$, $(4,5)$, $(3,6)$, $(2,3)$, $(1,4)$.
- **Published optimum:** $f(x^*) = 524.4508$
