# Formulation notes

Each problem in `enoppy` follows the formulation in the paper or reference evaluator its module is named after, even when that formulation diverges from standard benchmark literature. Because different papers reuse the same problem names with different bounds, coefficients, or constraint signs, provenance is tracked per module rather than assumed globally.

The CSV baselines under `tests/fixtures/` store deterministic input vectors with their objective and constraint values. Those files are regression snapshots: they catch unintended numerical drift across refactors, not errors in the underlying math. Verifying a formula requires checking it against the primary paper, the official competition evaluator, or the authors' code, and confirming published optima, feasibility, and finite domain behavior where available.

## Sources and sections consulted

| Module | Primary source | Secondary sources | Consulted sections or tables |
| --- | --- | --- | --- |
| `ihaoavoa_2022` | {cite}`xiao-2022` | {cite}`kumar-2021-rwmop` | **Read**: Section 5.2 (welded beam) and Section 5.4 (speed reducer) of {cite}`xiao-2022`; cross-checked against {cite}`kumar-2021-rwmop`. |
| `moeosma_2023` | {cite}`luo-2023` | {cite}`yin-moeosma-code`, {cite}`kumar-2021-rwmop` | **Article not read**: checked directly against the authors' source code {cite}`yin-moeosma-code`; batch plant cross-checked against {cite}`kumar-2021-rwmop`. |
| `pdo_2022` | {cite}`ezugwu-2022` | {cite}`kumar-2021-rwmop`, Prayogo et al. (2017) | **Article not read** (access-gated): verified against {cite}`kumar-2021-rwmop`, Prayogo et al. (2017), and Amir & Hasegawa (1989) for published optima and evaluator parity. |
| `rwco_2020` | {cite}`kumar-2020` | {cite}`suganthan-2020-rwco-code`, {cite}`kumar-2020-cec2020-guidelines` | **Source of truth**: `cec20_func.m` and `Cal_par.m` in {cite}`suganthan-2020-rwco-code` for all 57 problems; Table 4 of {cite}`kumar-2020` for published optima; {cite}`kumar-2020-cec2020-guidelines` for the $\|h(x)\| - 10^{-4} \le 0$ equality-folding rule. |

(changes-made)=
## Corrections made and rationale

### IHAOAVOA 2022

Corrections in this module resolve domain `NaN` failures and restore the exact objective value reported in {cite}`xiao-2022`.

| Problem | Issue | Correction & Rationale | Source |
| --- | --- | --- | --- |
| {doc}`Speed reducer design <problems/ihaoavoa_2022/speed_reducer>` | Negative radicand in $g_6$ produced `NaN` across the search box; leading coefficient `0.7584` missed the reported optimum. | Changed the $g_6$ constant to $+157.5 \times 10^6$ so the square root stays real, and restored the leading coefficient $0.7854$ to reproduce the published weight $2994.4711$. | Section 5.4 of {cite}`xiao-2022`, {cite}`kumar-2021-rwmop` |

### MOEOSMA 2023

Fixes here align constraint limits, material constants, and input immutability with the authors' implementation {cite}`yin-moeosma-code`.

| Problem | Issue | Correction & Rationale | Source |
| --- | --- | --- | --- |
| {doc}`Speed reducer design <problems/moeosma_2023/speed_reducer>` | Stress and second-objective limits did not match the authors' bounds. | Set $g_{10} = f_2 - 1100$ and $g_{11} = \text{stress} - 850$ to enforce the intended upper limits. | {cite}`yin-moeosma-code` |
| {doc}`Spring design <problems/moeosma_2023/spring>` | Evaluation mutated callers' vectors in place, and the spring index formula differed. | Copied the input vector in `amend_position` to keep evaluations side-effect-free, and defined the spring index as $C = x_2 / x_1$ ($D / d$). | {cite}`yin-moeosma-code` |
| {doc}`Vibrating platform design <problems/moeosma_2023/vibrating_platform>` | Negative $EI / \mu$ caused `NaN` in $f_1$, and layer constants had drifted. | Guarded the radical as $f_1 = -\frac{\pi}{2 L^2} \sqrt{\lvert EI / \mu \rvert}$ for finite evaluations and restored $(E_1, E_2, E_3) = (1.6, 70, 200)$, $(\rho_1, \rho_2, \rho_3) = (100, 2770, 7780)$, and $(c_1, c_2, c_3) = (500, 1500, 800)$. | {cite}`yin-moeosma-code` |
| {doc}`Multi-product batch plant <problems/moeosma_2023/multi_product_batch_plant>` | Incomplete bounds/constraints and missing integer rounding for unit counts. | Restored all 10 bounds, 10 per-tank combined capacity constraints, and half-away-from-zero rounding for $N_1, N_2, N_3$ to match {doc}`the CEC2020 synthesis batch plant <problems/rwco_2020/synthesis/multi_product_batch_plant>`. | {cite}`yin-moeosma-code`, {cite}`kumar-2021-rwmop` |

### PDO 2022

Because {cite}`ezugwu-2022` is access-gated, corrections in this module rely on cross-checks against {cite}`kumar-2021-rwmop`, Amir & Hasegawa (1989), and Prayogo et al. (2017) to guarantee valid bounds and reproducible optima.

| Problem | Issue | Correction & Rationale | Source |
| --- | --- | --- | --- |
| {doc}`Speed reducer design <problems/pdo_2022/speed_reducer>` | A 3-element tuple on the fifth bound broke bound unpacking and dimension checks. | Replaced it with the 2-tuple $(7.3, 8.3)$ so variable bounds unpack cleanly. | Bound validation |
| {doc}`Reinforced concrete beam <problems/pdo_2022/reinforced_concreate_beam>` | Steel cost coefficient did not reproduce the benchmark optimum. | Set the reinforcement coefficient to $29.4$ in $29.4 A_s + 0.6 b h$, reproducing $f = 359.208$ at $(A_s = 6.32, b = 34, h = 8.5)$. | Amir & Hasegawa (1989), Prayogo et al. (2017) |
| {doc}`Welded beam design <problems/pdo_2022/welded_beam>` | Polar moment $J$ and declared constraint count omitted the active shear constraint. | Adopted the Coello (2000) form $J \propto x_2^2 / 12 + ((x_1 + x_3) / 2)^2$ and declared all 7 constraints, activating $g_1$ and reproducing $f = 1.72486$. | {cite}`kumar-2021-rwmop` |

### RWCO 2020

Every problem in this suite is verified against `cec20_func.m` and `Cal_par.m` in {cite}`suganthan-2020-rwco-code` under the $|h(x)| - 10^{-4} \le 0$ equality-folding rule of {cite}`kumar-2020-cec2020-guidelines`. Compared to the frozen legacy implementation, corrections fall into three areas:

#### Shape and dimensionality alignments

| Problem | Issue | Correction & Rationale | Source |
| --- | --- | --- | --- |
| {doc}`Two-reactor synthesis <problems/rwco_2020/synthesis/two_reactor>` | Legacy code used 8 variables and 9 constraints, mismatching the official suite. | Rewrote to the official 7-variable, 8-constraint (4 equalities, 4 inequalities) formulation for evaluator parity. | `cec20_func.m`, `Cal_par.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Multi-product batch plant (synthesis) <problems/rwco_2020/synthesis/multi_product_batch_plant>` | Legacy code emitted 13 constraints instead of 10. | Combined per-tank capacity constraints into 10 inequalities to match the competition evaluator. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |

#### Runtime error fixes

| Problem | Issue | Correction & Rationale | Source |
| --- | --- | --- | --- |
| {doc}`Planetary gear train design <problems/rwco_2020/mechanical/planetary_gear_train_design_optimization>` | Wrong unpacking arity on the gear-train parameter table raised `ValueError` on every call. | Fixed the table unpacking arity so evaluations execute without error. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Step-cone pulley design <problems/rwco_2020/mechanical/step_cone_pulley>` | Returning a 2-D equality block caused a concatenation failure. | Flattened the equality block before concatenation to return a 1-D constraint vector. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Robot gripper design <problems/rwco_2020/mechanical/robot_gripper>` | Unpacked `fminbound()` into 2 values instead of 4 and lacked MATLAB's non-finite guard. | Unpacked all 4 values and replaced non-finite outputs with $10^4$ to match MATLAB evaluator behavior. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |

#### Numerical and indexing corrections

| Problem | Issue | Correction & Rationale | Source |
| --- | --- | --- | --- |
| {doc}`Heat exchanger network (case 1) <problems/rwco_2020/chemical/heat_exchanger_network_design_case1>` | Negative logarithm arguments in $h_7$ and $h_8$ caused `NaN` evaluations. | Added the $\ln(\lvert \cdot \rvert + 10^{-8})$ guard to keep the domain finite. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Heat exchanger network (case 2) <problems/rwco_2020/chemical/heat_exchanger_network_design_case2>` | Missing $0.6$ exponent on the third objective term. | Restored the power-law cost exponent $0.6$ to match the official objective. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Blending, pooling, and separation <problems/rwco_2020/chemical/blending_pooling_separation>` & {doc}`Nonsharp separation <problems/rwco_2020/chemical/propane_isobutane_n_butane_nonsharp_separation>` | Indexing typo duplicated `x[17] * x[36]` instead of `x[17] * x[37]`, and the two problems were swapped. | Fixed the mass-balance index and ordered the 38-variable problem before the 48-variable problem. | `cec20_func.m`, `Cal_par.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Process synthesis (02) <problems/rwco_2020/synthesis/process_synthesis02>` | Exponent on $(x_1 - 1)$ was $2$ instead of $22$. | Restored exponent $22$ to match `(x1 - 1).^22` in the evaluator. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Process design <problems/rwco_2020/synthesis/process_design>` | Printed paper text and competition code disagreed on variable indices. | Followed the competition evaluator's indexing so benchmark scores match official results. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Pressure vessel design <problems/rwco_2020/mechanical/pressure_vessel_design>` | Thickness constraints used raw continuous $x_1, x_2$ instead of discrete increments. | Applied the $0.0625$ discrete lattice $z_i = 0.0625 \cdot \operatorname{round}(x_i / 0.0625)$ inside constraints. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |
| {doc}`Three-bar truss design <problems/rwco_2020/mechanical/three_bar_truss_design>` | Third constraint $g_3$ was hard-coded to $0$. | Implemented $g_3 = \frac{1}{\sqrt{2} x_2 + x_1} P - \sigma$ to enforce the third stress limit. | `cec20_func.m` {cite}`suganthan-2020-rwco-code` |

(kept-as-published)=
## Kept as published (and why)

* {doc}`Welded beam design problem (IHAOAVOA) <problems/ihaoavoa_2022/welded_beam>`
  Matches Section 5.2 of {cite}`xiao-2022` as printed: the bending stress $6 P L / (E x_3^2 x_4)$ places Young's modulus $E$ in the denominator (making $g_2$ practically never active), and both the deflection and $J$ expressions differ from the standard Coello form. Kept verbatim to preserve fidelity to the source paper.

* {doc}`Speed reducer design problem (IHAOAVOA) <problems/ihaoavoa_2022/speed_reducer>`
  Matches Section 5.4 of {cite}`xiao-2022`: the lower bound $x_5 \ge 7.8$ is retained from the printed table even though the paper's own best solution uses $x_5 = 7.71532$. Conversely, the code retains $x_5, x_7$ in $g_6$ (where the paper prints $x_4, x_6$) and includes $0.7854 (x_4 x_6^2 + x_5 x_7^2)$ in the objective (omitted in print) because those terms are required to keep the paper's best solution feasible and reproduce its reported weight of $2994.4711$.

* {doc}`Spring design problem (MOEOSMA) <problems/moeosma_2023/spring>`
  Constraints and wire-gauge table match {cite}`yin-moeosma-code`, including the `0.0105` wire diameter entry (where standard gauge tables list `0.105`). Kept to match the authors' published code; see Open discrepancies below for discrete-index decoding differences.

* {doc}`Two-reactor synthesis problem (CEC2020) <problems/rwco_2020/synthesis/two_reactor>`
  Faithful to `cec20_func.m` and `Cal_par.m` in {cite}`suganthan-2020-rwco-code`: under the official `Cal_par.m` bounds, the four equality constraints are jointly over-determined ($z_1 + z_2 = 10$ through saturating reactor curves while $z_1 y_1 + z_2 y_2 = 10$ forces all output through a single reactor), so no strictly feasible point exists inside the box and the optimum reported in Table 4 of {cite}`kumar-2020` is unreachable.

* {doc}`Process design (CEC2020) <problems/rwco_2020/synthesis/process_design>`
  Faithful to `cec20_func.m` in {cite}`suganthan-2020-rwco-code`: uses $-0.835689 y_1 x_3$ (required to reach $f^* = 26887$ in Table 4 of {cite}`kumar-2020`) and applies the quadratic coefficient $-5.357854$ to $x_1^2$ rather than $x_3^2$, placing the $f^* = 26887$ point ($x_1 = 17.85$) slightly below the `Cal_par.m` box.

* {doc}`Multi-product batch plant (CEC2020 synthesis) <problems/rwco_2020/synthesis/multi_product_batch_plant>`
  Faithful to `cec20_func.m` in {cite}`suganthan-2020-rwco-code`: combines capacity constraints per tank into 10 inequalities. The optimum $f^* = 53638.94$ in Table 4 of {cite}`kumar-2020` lies on the boundary of a slightly larger box than `Cal_par.m`'s; inside the `Cal_par.m` bounds, the best attainable objective is approximately $6.6 \times 10^4$.

## Open discrepancies

These items were found during verification against {cite}`yin-moeosma-code` and were **not modified**:

| `moeosma_2023` problem | Discrepancy vs. authors' code |
| --- | --- |
| {doc}`Hydrostatic thrust bearing <problems/moeosma_2023/hydrostatic_thrust_bearing>` | Film thickness $h$, inlet pressure $P_0$, and load $W$ expressions differ; both objectives and several constraints evaluate to different values. |
| {doc}`Bulk carriers <problems/moeosma_2023/bulk_carriers>` | Capital cost factor $C_c$ uses $2.6$ (authors' code: $0.2 \times 1.3$); $g_3$ is $-L/T - 19$ (authors' code: $L/T - 19$). |
| {doc}`Car side impact <problems/moeosma_2023/car_side_impact>` | Constraint `g3` (noted as `g4` in earlier notes) adds $+0.018 x_2^2$, whereas the authors' code subtracts it. |
| {doc}`Water resource management <problems/moeosma_2023/water_resource_management>` | Constraint $g_3$ subtracts $54051.02$ (authors' code: $45948.98$). |
| {doc}`Spring design <problems/moeosma_2023/spring>` | `WIRE` is sorted ascending and indices are truncated (`int(x[0])`), whereas the authors' code indexes the unsorted list and rounds, so the same $x$ can decode to a different wire diameter. |
| {doc}`Speed reducer <problems/moeosma_2023/speed_reducer>` | Authors' code rounds the tooth count with bounds $(16.51, 28.49)$; `evaluate` here uses bounds $(17, 28)$ and does not invoke `amend_position` during evaluation. |
