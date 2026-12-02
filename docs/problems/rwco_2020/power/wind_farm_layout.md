# Wind Farm Layout Problem

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem models the placement of $15$ wind turbines on a $2000\text{ m} \times 2000\text{ m}$ square site to maximize expected annual energy production (expressed as minimizing its negative). The formulation accounts for Jensen wake interference across $24$ wind-direction sectors and $35$ wind-speed bins under a Weibull wind-speed distribution, subject to minimum inter-turbine spacing constraints.

- **Type:** Single-objective
- **Dimension:** $D = 30$
- **Constraints:** $m = 91$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_{2k-1}$ | $x$-coordinate $X_k$ of turbine $k$ ($k = 1, \dots, 15$) ($\text{m}$) | Continuous | $40.0$ | $1960.0$ |
| $x_{2k}$ | $y$-coordinate $Y_k$ of turbine $k$ ($k = 1, \dots, 15$) ($\text{m}$) | Continuous | $40.0$ | $1960.0$ |

## Objective Function

For each wind-direction sector $i = 1, \dots, 24$ centered at $\theta_i = (i - 0.5) \cdot 15^\circ$, the downwind and crosswind distances between turbines $k$ and $m$ ($k \ne m$) are

$$
d_{km} = \cos\theta_i (X_m - X_k) + \sin\theta_i (Y_m - Y_k), \qquad l_{km} = \sqrt{\max\!\left((X_m - X_k)^2 + (Y_m - Y_k)^2 - d_{km}^2,\; 0\right)}
$$

The pairwise Jensen wake deficit is

$$
\delta_{km} = \begin{cases}
\dfrac{a}{(1 + \kappa d_{km} / R)^2}, & \text{if } k \ne m,\; d_{km} > 0,\text{ and } d_{km}\kappa + R > l_{km} - R \\
0, & \text{otherwise}
\end{cases}
$$

where $a = 1 - \sqrt{1 - C_T}$. The combined wake deficit at turbine $k$ is $\delta_k = \sqrt{\sum_{m=1}^{15} \delta_{km}^2}$, yielding the effective Weibull scale parameter $c_{i,k} = C_i(1 - \delta_k)$. Across $35$ wind-speed bins $j = 1, \dots, 35$ with $v_{1,j} = 3.5 + (j - 1)\cdot 0.3$, $v_{2,j} = 3.5 + j\cdot 0.3$, and turbine power curve

$$
P_j = \frac{1500 \exp\!\left(\frac{v_{1,j} + v_{2,j}}{2} - 7.5\right)}{5 + \exp\!\left(\frac{v_{1,j} + v_{2,j}}{2} - 7.5\right)}
$$

the sector energy output (treating undefined terms at $c_{i,k} = 0$ as $0$) is

$$
E_i = \sum_{k=1}^{15}\left[\sum_{j=1}^{35} P_j\left(e^{-(v_{1,j}/c_{i,k})^K} - e^{-(v_{2,j}/c_{i,k})^K}\right) + 1500\left(e^{-(14.0/c_{i,k})^K} - e^{-(25.0/c_{i,k})^K}\right)\right]
$$

Minimize the negative expected energy output:

$$
f(x) = -\sum_{i=1}^{24} \text{fre}_i\, E_i
$$

## Constraints

Minimum inter-turbine separation of $5R = 200\text{ m}$ for $k = 1, \dots, 15$ and $m = k + 1, \dots, 14$ (91 inequalities, matching the CEC2020 evaluator):

$$
g_{k,m}(x) = 5 R - \sqrt{(X_k - X_m)^2 + (Y_k - Y_m)^2} \le 0
$$

## Constants and Published Baseline

- **Parameters:**
  - Number of turbines: $15$; rotor radius $R = 40.0\text{ m}$; thrust coefficient $C_T = 0.8$; wake decay constant $\kappa = 0.01$.
  - Wind-speed parameters: cut-in $3.5\text{ m/s}$, rated $14.0\text{ m/s}$, cut-out $25.0\text{ m/s}$, bin width $0.3\text{ m/s}$, Weibull shape $K = 2.0$.
  - Sector Weibull scale parameters ($24$ sectors):
    $$C = (7, 5, 5, 5, 5, 4, 5, 6, 7, 7, 8, 9.5, 10, 8.5, 8.5, 6.5, 4.6, 2.6, 8, 5, 6.4, 5.2, 4.5, 3.9)$$
  - Sector occurrence frequencies ($24$ sectors):
    $$\text{fre} = (0.0003, 0.0072, 0.0237, 0.0242, 0.0222, 0.0301, 0.0397, 0.0268, 0.0626, 0.0801, 0.1025, 0.1445, 0.1909, 0.1162, 0.0793, 0.0082, 0.0041, 0.0008, 0.001, 0.0005, 0.0013, 0.0031, 0.0085, 0.0222)$$
- **Published optimum:** $f(x^*) = -6273.1715$
