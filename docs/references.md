# References

The problems implemented in this library come from the following publications.

## Papers

* **ihaoavoa 2022**: [@xiao-2022] — *IHAOAVOA: An improved hybrid aquila optimizer and African vultures optimization algorithm for global optimization problems.*

* **moeosma 2023**: [@luo-2023] — *Multi-objective equilibrium optimizer slime mould algorithm and its application in solving engineering problems.*

* **pdo 2022**: [@ezugwu-2022] — *Prairie dog optimization algorithm.*

* **rwco 2020**: [@kumar-2020] — *A test-suite of non-convex constrained optimization problems from the real-world and some baseline results.* All **57** problems (RC01–RC57) are implemented, ported from the official competition evaluator [@suganthan-2020-rwco-code] under the published rules [@kumar-2020-cec2020-guidelines].

The [formulation notes](formulations.md) also check problems against the CEC2021
multi-objective suite [@kumar-2021-rwmop] and the MOEOSMA authors' code [@yin-moeosma-code].

The full bibliography is maintained in [`references.bib`](https://github.com/ltsim/enoppy-core/blob/main/references.bib).

## Citation

If you use enoppy in your project, we would appreciate a citation:

```code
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
