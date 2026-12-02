# Engineer

The base classes for all engineering design problems in enoppy. Every problem
in the library subclasses `EngineerProblem` (which extends the abstract
`EngineerBase`) and inherits its common interface: name, bounds, dimensions,
objectives, constraints, evaluation, and penalty handling. Problems declare their
shape with the `define` decorator below; the private attributes it writes
(`_name`, `_bounds`, `_n_dims`, `_f_global`, …) can also be given in the class
body or to the constructor, and each is exposed read-only. A problem's own
constants are UPPER_CASE `Final` attributes, or `ClassVar` when a subclass is
meant to replace them.

```{eval-rst}
.. autoclass:: enoppy.engineer.EngineerBase
   :members:
   :show-inheritance:

.. autoclass:: enoppy.engineer.EngineerProblem
   :members:
   :show-inheritance:
```

## Defining a problem

For a step-by-step guide with examples of custom problems, `Final`/`frozen` constants, `amend_position`, and `mixins`, see {doc}`/custom-problems`.

```{eval-rst}
.. autofunction:: enoppy.define.define
```

## Freezing a shared array

```{eval-rst}
.. autofunction:: enoppy.define.frozen
```
