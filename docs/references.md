# References

The problems implemented in this library come from the following publications.

## Papers

* **ihaoavoa 2022**: {cite}`xiao-2022` — *IHAOAVOA: An improved hybrid aquila optimizer and African vultures optimization algorithm for global optimization problems.*
* **moeosma 2023**: {cite}`luo-2023` — *Multi-objective equilibrium optimizer slime mould algorithm and its application in solving engineering problems.*
* **pdo 2022**: {cite}`ezugwu-2022` — *Prairie dog optimization algorithm.*
* **rwco 2020**: {cite}`kumar-2020` — *A test-suite of non-convex constrained optimization problems from the real-world and some baseline results.* All **57** problems from the IEEE CEC2020 real-world constrained suite are implemented, ported from the official competition evaluator {cite}`suganthan-2020-rwco-code` under the published rules {cite}`kumar-2020-cec2020-guidelines`.

The [formulation notes](formulations.md) also check problems against the CEC2021
multi-objective suite {cite}`kumar-2021-rwmop` and the MOEOSMA authors' code
{cite}`yin-moeosma-code`.

The full bibliography is maintained in [`references.bib`](https://github.com/ltsim/enoppy-core/blob/main/references.bib).

## Bibliography

```{bibliography}
:style: unsrt
```

## Citation

If you use enoppy in your project, we would appreciate a citation:

```bibtex
@software{nguyen_van_thieu_2023_7953207,
  author       = {Nguyen Van Thieu},
  title        = {ENOPPY: A Python Library for Engineering Optimization Problems},
  year         = 2023,
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.7953206},
  url          = {https://github.com/thieu1995/enoppy}
}
```

A machine-readable version is also available in [`CITATION.cff`](https://github.com/ltsim/enoppy-core/blob/main/CITATION.cff).
