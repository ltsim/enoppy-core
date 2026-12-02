# Encoder

`enoppy.utils.LabelEncoder` encodes categorical labels as integer indices. It
learns the sorted unique labels with `fit` and maps each label to its position in
that sorted array. `transform` raises `ValueError` for a label it did not see
during fitting, and `inverse_transform` raises for a code that is not an integer
index into the fitted vocabulary, rather than silently producing a wrong label.
Both raise while the encoder is unfitted.

```{eval-rst}
.. automodule:: enoppy.utils.encoder
   :members:
   :show-inheritance:
```
