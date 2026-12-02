# Four-Stage Gear Box Problem

**Source:** {cite}`kumar-2020`

## Problem Overview

This mixed-discrete optimization problem minimizes the total gear weight of a four-stage gear box. The 22 design variables select the pinion and gear tooth counts, discrete face widths, and discrete shaft center coordinates for each stage, subject to bending stress, surface durability, undercutting, pitch diameter, housing envelope, gear-tooth interference, and overall speed-ratio constraints.

- **Type:** Single-objective
- **Dimension:** $D = 22$
- **Constraints:** $m = 86$ inequalities, $p = 0$ equalities

## Decision Variables and Bounds

All 22 decision variables are rounded to the nearest integer (round-half-to-even) prior to evaluation. Variables $x_9, \dots, x_{12}$ are clamped to $\{1, 2, 3, 4\}$ to index the discrete face-width table $\mathcal{P}$, yielding $b_1, \dots, b_4$. Variables $x_{13}, \dots, x_{22}$ are clamped to $\{1, \dots, 9\}$ to index the discrete coordinate table $\mathcal{XY}$, yielding $(x_{p1}, x_{g1}, x_{g2}, x_{g3}, x_{g4}, y_{p1}, y_{g1}, y_{g2}, y_{g3}, y_{g4})$.

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1, \dots, x_8$ | Tooth counts $N_{p1}, N_{g1}, N_{p2}, N_{g2}, N_{p3}, N_{g3}, N_{p4}, N_{g4}$ | Integer | $6.51$ | $76.49$ |
| $x_9, \dots, x_{12}$ | 1-based face-width indices selecting $b_1, \dots, b_4 \in \mathcal{P}$ | Discrete | $0.51$ | $4.49$ |
| $x_{13}, \dots, x_{22}$ | 1-based coordinate indices selecting shaft positions in $\mathcal{XY}$ | Discrete | $0.51$ | $9.49$ |

## Objective Function

With stage center distances $c_k = \sqrt{(x_{gk} - x_{p1})^2 + (y_{gk} - y_{p1})^2}$ for $k = 1, 2, 3, 4$, minimize:

$$
f(x) = \frac{\pi}{1000} \sum_{k=1}^{4} b_k c_k^2 \frac{N_{pk}^2 + N_{gk}^2}{\left(N_{pk} + N_{gk}\right)^2}
$$

## Constraints

Let $R_{\text{bend}} = \frac{\sigma_N J_R}{0.0167 W K_o K_m}$, $R_{\text{cont}} = \left(\frac{\sigma_H}{C_p}\right)^2 \frac{\sin\phi \cos\phi}{0.0334 W K_o K_m}$, and define the stage front factors:

$$
F_1 = \frac{366000}{\pi W_1}, \qquad F_k = F_{k-1} \frac{N_{p,k-1}}{N_{g,k-1}} \quad (k = 2, 3, 4)
$$

Let $v_{p,k} = \frac{(N_{pk}+2)c_k}{N_{pk}+N_{gk}}$ and $v_{g,k} = \frac{(N_{gk}+2)c_k}{N_{pk}+N_{gk}}$, with pinion coordinates $p_x = (x_{p1}, x_{g2}, x_{g3}, x_{g4})$, $p_y = (y_{p1}, y_{g2}, y_{g3}, y_{g4})$ and gear coordinates $q_x = (x_{g1}, x_{g2}, x_{g3}, x_{g4})$, $q_y = (y_{g1}, y_{g2}, y_{g3}, y_{g4})$. Subject to (with $\pm\infty$ values replaced by $10^6$):

$$
\begin{aligned}
g_{2k-1}(x) &= \left(F_k + \frac{2c_k N_{pk}}{N_{pk}+N_{gk}}\right)\frac{(N_{pk}+N_{gk})^2}{4 b_k c_k^2 N_{pk}} - R_{\text{bend}} \le 0 && (k = 1, \dots, 4) \\
g_{2k}(x) &= \left(F_k + \frac{2c_k N_{pk}}{N_{pk}+N_{gk}}\right)\frac{(N_{pk}+N_{gk})^3}{4 b_k c_k^2 N_{gk} N_{pk}^2} - R_{\text{cont}} \le 0 && (k = 1, \dots, 4) \\
g_{8+k}(x) &= CR_{\min}\pi\cos\phi - N_{pk}\sqrt{\frac{\sin^2\phi}{4} + \frac{1}{N_{pk}} + \frac{1}{N_{pk}^2}} - N_{gk}\sqrt{\frac{\sin^2\phi}{4} + \frac{1}{N_{gk}} + \frac{1}{N_{gk}^2}} + \frac{\sin\phi\left(N_{pk}+N_{gk}\right)}{2} \le 0 && (k = 1, \dots, 4) \\
g_{11+2k}(x) &= D_{\min} - \frac{2 c_k N_{pk}}{N_{pk}+N_{gk}} \le 0 && (k = 1, \dots, 4) \\
g_{12+2k}(x) &= D_{\min} - \frac{2 c_k N_{gk}}{N_{pk}+N_{gk}} \le 0 && (k = 1, \dots, 4) \\
g_{20+k}(x) &= p_{x,k} + v_{p,k} - L_{\max} \le 0 && (k = 1, \dots, 4) \\
g_{24+k}(x) &= p_{y,k} + v_{p,k} - L_{\max} \le 0 && (k = 1, \dots, 4) \\
g_{28+k}(x) &= -p_{x,k} + v_{p,k} \le 0 && (k = 1, \dots, 4) \\
g_{32+k}(x) &= -p_{y,k} + v_{p,k} \le 0 && (k = 1, \dots, 4) \\
g_{36+k}(x) &= q_{x,k} + v_{g,k} - L_{\max} \le 0 && (k = 1, \dots, 4) \\
g_{40+k}(x) &= q_{y,k} + v_{g,k} - L_{\max} \le 0 && (k = 1, \dots, 4) \\
g_{44+k}(x) &= -q_{x,k} + v_{g,k} \le 0 && (k = 1, \dots, 4) \\
g_{48+k}(x) &= -q_{y,k} + v_{g,k} \le 0 && (k = 1, \dots, 4)
\end{aligned}
$$

Constraints $g_{53}, \dots, g_{84}$ enforce eight 4-stage gear-tooth-interference polynomials of the form

$$
g_{48 + 4j + k}(x) = s_j \left(\alpha_j c_k - S_{j,k}\right) \prod_{r \in \mathcal{R}_j} (b_k - r) \le 0 \qquad (j = 1, \dots, 8;\; k = 1, \dots, 4)
$$

with block tuples $(\alpha_j, \mathcal{R}_j, s_j)$ given by $(0.945, \{5.715, 8.255, 12.70\}, -1)$, $(0.646, \{3.175, 8.255, 12.70\}, +1)$, $(0.504, \{3.175, 5.715, 12.70\}, -1)$, $(0.0, \{3.175, 5.715, 8.255\}, +1)$, $(-1.812, \{5.715, 8.255, 12.70\}, -1)$, $(-0.945, \{3.175, 8.255, 12.70\}, +1)$, $(-0.646, \{3.175, 5.715, 12.70\}, -1)$, and $(-0.504, \{3.175, 5.715, 8.255\}, +1)$, where $S_{j,k} = N_{pk} + N_{gk}$ except for $j = 7$ ($\alpha_7 = -0.646$), where $S_{7,3} = N_{p2} + N_{g3}$ and $S_{7,4} = N_{p3} + N_{g4}$.

Finally, with $r_{\text{total}} = \frac{N_{p1}N_{p2}N_{p3}N_{p4}}{N_{g1}N_{g2}N_{g3}N_{g4}}$, the output speed-ratio constraints are:

$$
\begin{aligned}
g_{85}(x) &= W_{\min} - W_1 r_{\text{total}} \le 0 \\
g_{86}(x) &= -W_{\max} + W_1 r_{\text{total}} \le 0
\end{aligned}
$$

## Constants and Published Baseline

- **Parameters:** Discrete face-width table $\mathcal{P} = [3.175, 5.715, 8.255, 12.7]$; discrete coordinate table $\mathcal{XY} = [12.7, 25.4, 38.1, 50.8, 63.5, 76.2, 88.9, 101.6, 114.3]$; design constants $CR_{\min} = 1.4$, $D_{\min} = 25.4$, $\phi = \frac{20\pi}{180}$, $W = 55.9$, $J_R = 0.2$, $K_m = 1.6$, $K_o = 1.5$, $L_{\max} = 127$, $\sigma_H = 3290$, $\sigma_N = 2090$, $W_1 = 5000$, $W_{\min} = 245$, $W_{\max} = 255$, and $C_p = 464$.
- **Published optimum:** $f(x^*) = 35.3592$
