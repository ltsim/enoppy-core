# Functions

Declaration helpers for engineering problems. Library code imports them from
`enoppy.functions`; user code normally takes them from the package root:

```python
from typing import Final

import numpy as np
import enoppy as enp
from enoppy import EngineerProblem


@enp.define(name="Weighted sum", bounds=[(0.0, 1.0)] * 3, n_cons=0)
class WeightedSumProblem(EngineerProblem):
    WEIGHTS: Final[np.ndarray] = enp.Static[[0.2, 0.5, 0.3]]

    def objectives(self, x: np.ndarray) -> np.ndarray:
        return np.array([float(np.dot(self.WEIGHTS, x))])
```

Always annotate the destination — `Final[np.ndarray]`, `ClassVar[np.ndarray]`,
or a plain `np.ndarray` for a local. mypy treats an unannotated
`name = Static[...]` assignment as a type alias rather than a value.

```{eval-rst}
.. autofunction:: enoppy.functions.define

.. autoclass:: enoppy.functions.Static
```
