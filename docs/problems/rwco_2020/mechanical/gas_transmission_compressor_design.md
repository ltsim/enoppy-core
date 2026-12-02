# Gas Transmission Compressor Design

**Source:** {cite}`kumar-2020`

## Problem Overview

This problem models the minimum-cost design of a gas pipeline transmission compressor system. Four continuous decision variables determine the pipeline segment length, compression ratio, inner pipe diameter, and compressor station spacing subject to a single nonlinear pressure-ratio constraint.

- **Type:** Single-objective
- **Dimension:** $D = 4$
- **Constraints:** $m = 1$ inequality, $p = 0$ equalities

## Decision Variables and Bounds

| Variable | Symbol / Meaning | Domain | Lower Bound | Upper Bound |
| :--- | :--- | :--- | :--- | :--- |
| $x_1$ | Compressor station spacing | Continuous | $20$ | $50$ |
| $x_2$ | Compression ratio | Continuous | $1$ | $10$ |
| $x_3$ | Inner pipe diameter | Continuous | $20$ | $50$ |
| $x_4$ | Auxiliary design parameter | Continuous | $0.1$ | $60$ |

## Objective Function

Minimize:

$$
f(x) = 8.61 \times 10^5 x_1^{0.5} x_2 x_3^{-2/3} x_4^{-1/2} + 3.69 \times 10^4 x_3 + 7.72 \times 10^8 x_1^{-1} x_2^{0.219} - 765.43 \times 10^6 x_1^{-1}
$$

## Constraints

Subject to:

$$
g_1(x) = x_4 x_2^{-2} + x_2^{-2} - 1 \le 0
$$

## Constants and Published Baseline

- **Parameters:** All cost and physical coefficients appear directly in the objective and constraint expressions above.
- **Published optimum:** $f(x^*) = 2964895.4173$
