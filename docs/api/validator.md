# Validator

`enoppy.utils` provides small validation helpers: `is_in_bound` and
`is_str_in_list` return a boolean, while the `check_*` functions validate a value,
raise `ValueError` when it is unacceptable, and return the value in its canonical
type. Bounds are inclusive for both tuple and list inputs, single-element tuples
are accepted where a sequence is expected, `check_int` accepts integral floats
(`3.0`) but rejects booleans and non-integral floats, and `check_float` accepts
integers but rejects booleans.

```{eval-rst}
.. automodule:: enoppy.utils.validator
   :members:
   :show-inheritance:
```
