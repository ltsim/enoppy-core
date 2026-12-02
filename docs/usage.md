# Problem Structure & Usage

Every benchmark in `enoppy-core` is formulated as a bounded, constrained (or unconstrained) optimization problem over a $D$-dimensional decision vector $x = (x_1, \dots, x_D) \in \mathbb{R}^D$.

## Decision Variables and Bounds

Each decision variable $x_i$ is restricted to a box-constrained domain defined by lower and upper bounds:

$$
l_i \le x_i \le u_i, \quad i = 1, \dots, D.
$$

Problems may involve continuous variables, integer/discrete variables, or mixed-integer variables. For problems with discrete or integer variables, continuous candidate vectors are rounded or mapped to valid discrete values prior to evaluating the objective and constraint functions, matching the convention of the original benchmark specifications.

## Objective Functions

A problem defines $M \ge 1$ objective functions to be minimized simultaneously:

$$
\min_{x} \; f(x) = \big(f_1(x), \dots, f_M(x)\big).
$$

- **Single-objective problems** ($M = 1$) seek a single global minimum $f(x^*)$.
- **Multi-objective problems** ($M > 1$) seek a Pareto-optimal trade-off front across competing objectives.

## Constraints and Equality Tolerance

Constrained problems define $m$ inequality constraints and $p$ equality constraints. Throughout the library, feasibility follows the standard non-positive convention:

$$
g_j(x) \le 0, \quad j = 1, \dots, m.
$$

Equality constraints $h_k(x) = 0$ ($k = 1, \dots, p$) are folded into inequality form using a tolerance $\varepsilon = 10^{-4}$ (the IEEE CEC2020 convention):

$$
|h_k(x)| - 10^{-4} \le 0, \quad k = 1, \dots, p.
$$

A candidate solution $x$ is feasible if and only if every inequality and folded equality constraint satisfies the $\le 0$ condition.

## Penalty Formulation

To combine objective values and constraint violations into a scalar fitness value for single-objective solvers, constrained problems use an additive penalty formulation. By default, any positive constraint violation $\max(0, g_j(x))$ is penalized linearly with a large weight $w = 10^8$:

$$
F(x) = \sum_{r=1}^{M} f_r(x) + w \sum_{j=1}^{m + p} \max\big(0,\, \tilde{g}_j(x)\big),
$$

where $\tilde{g}_j(x)$ denotes the combined vector of inequality constraints and tolerance-folded equality constraints. Custom penalty functions can also be supplied when a different constraint-handling strategy is desired.

## Engineering Domains

The 82 problems are drawn from four source publications, including the 57-problem IEEE CEC2020 real-world constrained optimization suite covering six engineering areas:

- Industrial chemical processes
- Process synthesis and design
- Mechanical engineering
- Power systems
- Power electronics
- Livestock feed ration optimization

## Where to go next

* [Engineering Problems](problems/index.md) — mathematical formulations for all 82 problems.
* [API Reference](api/index.md) — module and class documentation.
* [References](references.md) — source publications and citation information.
