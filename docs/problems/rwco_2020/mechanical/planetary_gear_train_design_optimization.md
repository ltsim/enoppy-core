# Planetary Gear Train Design Optimization

**Source:** {cite}`kumar-2020`; equality-handling rules {cite}`kumar-2020-cec2020-guidelines` ($\varepsilon = 10^{-4}$).

## Problem Overview

This problem minimizes the maximum transmission ratio error of an automotive planetary gear train by selecting integer gear tooth counts, the number of planet gears, and two gear modules, subject to ten geometric inequality constraints and one assembly equality constraint.

- **Type:** Single-objective
- **Dimension:** $D = 9$
- **Constraints:** $m = 10$ inequalities, $p = 1$ equality

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Gear teeth count $N_1$ | Discrete | $16.51$ | $96.49$ |
| $x_2$ | Gear teeth count $N_2$ | Discrete | $13.51$ | $54.49$ |
| $x_3$ | Gear teeth count $N_3$ | Discrete | $13.51$ | $51.49$ |
| $x_4$ | Gear teeth count $N_4$ | Discrete | $16.51$ | $46.49$ |
| $x_5$ | Gear teeth count $N_5$ | Discrete | $13.51$ | $51.49$ |
| $x_6$ | Gear teeth count $N_6$ | Discrete | $47.51$ | $124.49$ |
| $x_7$ | Index for number of planets $p$ | Discrete | $0.51$ | $3.49$ |
| $x_8$ | Index for gear module $m_1$ | Discrete | $0.51$ | $6.49$ |
| $x_9$ | Index for gear module $m_2$ | Discrete | $0.51$ | $6.49$ |

All variables are transformed via $x' = \operatorname{round}(|x|)$, with $x'_7$ clamped to $[1, 3]$ and $x'_8, x'_9$ clamped to $[1, 6]$. Using 1-based indexing:

$$
(N_1, N_2, N_3, N_4, N_5, N_6) = (x'_1, x'_2, x'_3, x'_4, x'_5, x'_6), \quad p = P_{\text{ind}}[x'_7], \quad m_1 = m_{\text{ind}}[x'_8], \quad m_2 = m_{\text{ind}}[x'_9]
$$

where $P_{\text{ind}} = (3, 4, 5)$ and $m_{\text{ind}} = (1.75, 2.0, 2.25, 2.5, 2.75, 3.0)$.

## Objective Function

Using the gear ratios $i_1 = \dfrac{N_6}{N_4}$, $i_2 = \dfrac{N_6 (N_1 N_3 + N_2 N_4)}{N_1 N_3 (N_6 - N_4)}$, and $i_R = -\dfrac{N_2 N_6}{N_1 N_3}$ with targets $i_{01} = 3.11$, $i_{02} = 1.84$, and $i_{0R} = -3.11$, minimize:

$$
f(x) = \max\left(i_1 - i_{01},\; i_2 - i_{02},\; i_R - i_{0R}\right)
$$

## Constraints

Let $\text{arg} = \dfrac{(N_6 - N_3)^2 + (N_4 + N_5)^2 - (N_3 + N_5)^2}{2 (N_6 - N_3)(N_4 + N_5)}$. If $|\text{arg}| > 1$ or non-finite, $g_8(x) = 10^6$; otherwise let $\beta = \arccos(\text{arg})$.

Subject to:

$$
\begin{aligned}
g_1(x) &= m_2 (N_6 + 2.5) - D_{\max} \le 0 \\
g_2(x) &= m_1 (N_1 + N_2) + m_1 (N_2 + 2) - D_{\max} \le 0 \\
g_3(x) &= m_2 (N_4 + N_5) + m_2 (N_5 + 2) - D_{\max} \le 0 \\
g_4(x) &= |m_1 (N_1 + N_2) - m_2 (N_6 - N_3)| - m_1 - m_2 \le 0 \\
g_5(x) &= -\left((N_1 + N_2) \sin\!\left(\frac{\pi}{p}\right) - N_2 - 2 - \delta_{22}\right) \le 0 \\
g_6(x) &= -\left((N_6 - N_3) \sin\!\left(\frac{\pi}{p}\right) - N_3 - 2 - \delta_{33}\right) \le 0 \\
g_7(x) &= -\left((N_4 + N_5) \sin\!\left(\frac{\pi}{p}\right) - N_5 - 2 - \delta_{55}\right) \le 0 \\
g_8(x) &= (N_3 + N_5 + 2 + \delta_{35})^2 - \left((N_6 - N_3)^2 + (N_4 + N_5)^2 - 2 (N_6 - N_3)(N_4 + N_5) \cos\!\left(\frac{2\pi}{p} - \beta\right)\right) \le 0 \\
g_9(x) &= -(N_6 - 2 N_3 - N_4 - 4 - 2 \delta_{34}) \le 0 \\
g_{10}(x) &= -(N_6 - N_4 - 2 N_5 - 4 - 2 \delta_{56}) \le 0 \\
h_1(x) &= (N_6 - N_4) \bmod p = 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** $P_{\text{ind}} = (3, 4, 5)$, $m_{\text{ind}} = (1.75, 2.0, 2.25, 2.5, 2.75, 3.0)$, $D_{\max} = 220$, $\delta_{22} = \delta_{33} = \delta_{55} = \delta_{35} = \delta_{34} = \delta_{56} = 0.5$, $\varepsilon = 10^{-4}$.
- **Published optimum:** $f(x^*) = 0.5258$
