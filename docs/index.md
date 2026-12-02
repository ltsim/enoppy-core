# enoppy-core

**A curated collection of 82 real-world engineering optimization problems.**

[![PyPI - Version](https://img.shields.io/pypi/v/enoppy-core?style=flat-square)](https://pypi.org/project/enoppy-core/)
[![PyPI - Downloads](https://img.shields.io/pypi/dm/enoppy-core?style=flat-square)](https://pypi.org/project/enoppy-core/)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/enoppy-core?style=flat-square)
![PyPI - Wheel](https://img.shields.io/pypi/wheel/enoppy-core?style=flat-square)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg?style=flat-square)](https://www.gnu.org/licenses/gpl-3.0)
[![Docs](https://img.shields.io/github/actions/workflow/status/ltsim/enoppy-core/docs.yml?style=flat-square&logo=githubpages&label=Docs)](https://ltsim.github.io/enoppy-core/)
[![Testing](https://img.shields.io/github/actions/workflow/status/ltsim/enoppy-core/test.yml?style=flat-square&logo=pytest&label=Testing)](https://github.com/ltsim/enoppy-core/actions)

## Overview

* **82 engineering problems**: Real-world single- and multi-objective constrained design problems from four benchmark suites and research papers—spanning structural, mechanical, chemical, process synthesis, power systems, power electronics, and livestock feed ration optimization—including the complete 57-problem IEEE CEC2020 real-world constrained suite.
* **Faithful to the papers**: Each problem implements the objectives, constraints, variable bounds, and published optima or baseline references as reported in the literature, with full bibliographic metadata.
* **Unified mathematical formulation**: Every benchmark follows a consistent formulation over decision variables, box bounds, objective functions, inequality and equality constraints, and penalty-based evaluation.

## Contents

```{toctree}
:maxdepth: 2

usage
problems/index
custom-problems
formulations
api/index
references
```
