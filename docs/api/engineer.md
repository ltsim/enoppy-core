# Engineer

The abstract base class for all engineering design problems in enoppy. Every
problem in the library is a subclass of `Engineer` and inherits its common
interface: name, bounds, dimensions, objectives, constraints, evaluation, and
penalty handling. Problems declare their shape with the `define` decorator below;
the private attributes it writes (`_name`, `_bounds`, `_n_dims`, `_f_global`, …)
can also be given in the class body or to the constructor, and each is exposed
read-only. A problem's own constants are UPPER_CASE `Final` attributes, or
`ClassVar` when a subclass is meant to replace them.

::: enoppy.engineer.Engineer

## Defining a problem

::: enoppy.define.define

## Freezing a shared array

::: enoppy.define.frozen
