# Topology Optimization

**Source:** {cite}`kumar-2020`

## Problem Overview

This structural continuum topology optimization problem minimizes the compliance of a half-MBB beam discretized on a $3 \times 10$ bilinear Q4 finite-element mesh using the Solid Isotropic Material with Penalization (SIMP) method. The 30 continuous decision variables represent elemental material densities, and the 30 inequality constraints correspond to the mesh-independently filtered compliance sensitivities.

- **Type:** Single-objective
- **Dimension:** $D = 30$
- **Constraints:** $m = 30$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

The 30-dimensional vector $x$ is reshaped in column-major order into the elemental density matrix $X \in \mathbb{R}^{10 \times 3}$ ($n_x = 3$, $n_y = 10$).

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_{30}$ | Elemental material density $X_{e_y, e_x}$ | Continuous | $0.001$ | $1.0$ |

## Objective Function

Minimize the half-MBB-beam compliance with SIMP penalty $p = 3$:

$$
f(x) = \sum_{e_x=1}^{3} \sum_{e_y=1}^{10} X_{e_y, e_x}^p \, U_e^T K_E U_e
$$

where $U_e$ is the elemental displacement vector obtained from the global finite-element equilibrium system $K(X)U = F$, with fixed degrees of freedom $0, \dots, 21$ ($U_{\text{fixed}} = 0$) and vertical point load $F_{\text{load}} = -10000$ applied at the last degree of freedom.

## Constraints

Subject to the 30 constraints $g_1(x), \dots, g_{30}(x) \le 0$ formed by flattening the filtered sensitivity matrix $\widehat{dc}$:

$$
\begin{aligned}
dc_{e_y, e_x} &= -p \, X_{e_y, e_x}^{p - 1} \, U_e^T K_E U_e \\
\widehat{dc}_{j, i} &= \frac{\sum_{k,m} \max\!\left(0, r_{\min} - \sqrt{(i-k)^2 + (j-m)^2}\right) X_{m,k} \, dc_{m,k}}{X_{j,i} \sum_{k,m} \max\!\left(0, r_{\min} - \sqrt{(i-k)^2 + (j-m)^2}\right)} \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Mesh dimensions $n_x = 3$, $n_y = 10$, SIMP penalty $p = 3$, Young's modulus $E = 2.06 \times 10^8$, Poisson's ratio $\nu = 0.3$, applied load $F_{\text{load}} = -10000$, and filter radius $r_{\min} = 1.5$.
- **Published optimum:** $f(x^*) = 2.6393$
