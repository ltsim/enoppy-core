# Engineer

The base classes for all engineering design problems in enoppy. Every problem is
declared with the `define` decorator and inherits `EngineerProblem`, the concrete
base that supplies the engine; `EngineerBase` is the abstract class that defines the
common interface: name, bounds, dimensions, objectives, constraints, evaluation,
and penalty handling.

A shared base is passed through `mixins=` rather than written as a direct base.
Problems declare their shape with `define` (`strict=True` by default validates
names, counts, bounds, optima and objectives at decoration time; a callable shape
is resolved and checked once if it can be); the private attributes it writes
(`_name`, `_bounds`, `_n_dims`, `_f_global`, …) can also be given in the class
body or to the constructor, and each is exposed read-only. A problem's own
constants are UPPER_CASE `Final` attributes, or `ClassVar` when a subclass is
meant to replace them.

## Base classes

::: enoppy.engineer.EngineerBase

::: enoppy.engineer.EngineerProblem

## Defining a problem

::: enoppy.define.define

## Freezing a shared array

::: enoppy.define.frozen
