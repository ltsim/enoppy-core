# API Reference

This reference is organised by module. Each page documents a module's classes
and their members (methods, properties, and attributes).

## Core

```{toctree}
:maxdepth: 2
:caption: Core

engineer
functions
```

* [Engineer](engineer.md) — The base classes (`EngineerBase`, `EngineerProblem`) for every engineering problem in the library.
* [Functions](functions.md) — The `define` decorator and the `Static` read-only array constant.

## Utilities

```{toctree}
:maxdepth: 2
:caption: Utilities

encoder
validator
```

* [Encoder](encoder.md) — `LabelEncoder` for encoding categorical labels as integer indices.
* [Validator](validator.md) — Input validation helpers (`is_in_bound`, `is_str_in_list`, `check_*`).

## Engineering Problems

```{toctree}
:maxdepth: 2
:caption: Engineering Problems

ihaoavoa_2022
moeosma_2023
pdo_2022
rwco_2020
```

* [ihaoavoa 2022](ihaoavoa_2022.md) — Engineering problems from the IHAOAVOA 2022 paper.
* [moeosma 2023](moeosma_2023.md) — Engineering problems from the MOEOSMA 2023 paper.
* [pdo 2022](pdo_2022.md) — Engineering problems from the PDO 2022 paper.
* [rwco 2020](rwco_2020.md) — Real-world constrained optimization problems from the RWCO 2020 test suite: all 57 IEEE CEC2020 benchmarks.
