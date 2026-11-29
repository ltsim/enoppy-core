# Formulation notes

Each problem follows the paper its module is named after, even where that paper
differs from other literature. This page records what has been checked, what was
changed and what is still open.

The recorded baselines under `tests/fixtures/` detect changes in values. They do
not show that a formula is correct.

## Sources

| Module | Primary source used | Read |
| --- | --- | --- |
| `ihaoavoa_2022` | [IHAOAVOA paper](https://doi.org/10.3934/mbe.2022512), sections 5.2 and 5.4 | Yes |
| `moeosma_2023` | [MOEOSMA authors' code](https://github.com/Shihong-Yin/MOEOSMA), commit `f87d372` | Code only, not the article |
| `pdo_2022` | PDO paper | No: behind a login |

Secondary sources: the
[CEC2021 real-world multi-objective suite](https://github.com/P-N-Suganthan/2021-RW-MOP)
and [Prayogo et al. 2017](https://pdfs.semanticscholar.org/1965/9bb0283c1efbc62f126da84e65d44b76677d.pdf).

## Changes made

| Problem | Change | Evidence |
| --- | --- | --- |
| ihaoavoa speed reducer | `g6` sign, `+ 157.5e6` | Paper; the old form was NaN |
| ihaoavoa speed reducer | Coefficient `0.7584` to `0.7854` | Paper; its best solution gives its weight 2994.47 |
| moeosma speed reducer | `g10 = f2 - 1100`, `g11 = stress - 850` | Authors' code |
| moeosma spring | `C = x2 / x1` | Authors' code |
| moeosma vibrating platform | Layer constants and `sqrt(abs(EI/mu))` | Authors' code |
| moeosma batch plant | 10 bounds, 10 constraints, rounded unit counts | Authors' code |
| pdo speed reducer | Fifth bound `(7.3, 8.3)` | The old tuple had three elements |
| pdo reinforced concrete beam | Cost coefficient `29.4` | Prayogo et al.: reproduces 359.208. **PDO paper unread** |
| pdo welded beam | `J` in the Coello form, 7 constraints declared | CEC2021 evaluator. **PDO paper unread** |

## Kept as published

* **ihaoavoa welded beam**: matches the paper as printed. Its bending stress
  `6PL / (E x3^2 x4)` has `E` in the denominator, so `g2` is practically never
  active, and its deflection and `J` differ from the Coello form.
* **ihaoavoa speed reducer**: the bound `x5 >= 7.8` is the paper's, although its
  own best solution has `x5 = 7.71532`. The paper prints `g6` with `x4` and
  `x6`; the code uses `x5` and `x7`, which keeps that solution feasible. The
  printed objective also omits `0.7854 (x4 x6^2 + x5 x7^2)`; the code keeps the
  term, without which the paper's reported weight is not reproduced.
* **moeosma spring**: the constraints agree with the authors' code, including the
  wire diameter `0.0105` (the standard gauge table suggests `0.105`). Decoding of
  the discrete variables differs; see below.

## Open discrepancies

Found while checking, **not changed**. All compare with the MOEOSMA authors' code.

| `moeosma_2023` problem | Difference |
| --- | --- |
| `HydrostaticThrustBearingProblem` | Film thickness, inlet pressure and load expressions differ; both objectives and several constraints have different values |
| `BulkCarriersProblem` | Capital cost factor is `2.6` (authors: `0.2 * 1.3`); `g3` is `-L/T - 19` (authors: `L/T - 19`) |
| `CarSideImpactProblem` | `g4` adds `0.018 * x[1]**2` (the authors subtract it) |
| `WaterResourceManagementProblem` | `g3` subtracts `54051.02` (authors: `45948.98`) |
| `SpringProblem` | The wire list is sorted and indices are truncated, while the authors index the unsorted list and round, so the same `x` can decode to another diameter |
| `SpeedReducerProblem` | Authors round the tooth count with bounds `(16.51, 28.49)`; `evaluate` here does not round |
