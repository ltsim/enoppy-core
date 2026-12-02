#!/usr/bin/env python
# Created by "Thieu" at 13:58, 09/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Preprocessing encoders."""

from collections.abc import Sequence
from typing import Any

import numpy as np


class LabelEncoder:
    """
    Encode categorical labels as integer indices.

    The encoder learns the sorted unique labels with :meth:`fit` and maps each
    of them to its position in that sorted array. Calling :meth:`transform`
    with a label that was not seen during fitting raises a ``ValueError``
    instead of silently encoding it.

    Attributes
    ----------
    unique_labels : np.ndarray or None
        The sorted unique labels seen by :meth:`fit`, or ``None`` while the
        encoder is unfitted.
    label_to_index : dict[Any, int]
        Mapping from each label in ``unique_labels`` to its integer index.
    """

    def __init__(self) -> None:
        """Create an unfitted label encoder."""
        self.unique_labels: np.ndarray | None = None
        self.label_to_index: dict[Any, int] = {}

    def fit(self, y: Sequence[Any] | np.ndarray) -> None:
        """
        Fit the label encoder to a set of labels.

        Parameters
        ----------
        y : Sequence[Any] or np.ndarray
            Labels to encode. The sorted unique values become the encoder's
            vocabulary.

        Returns
        -------
        None
            The encoder is fitted in place.
        """
        self.unique_labels = np.unique(y)
        self.label_to_index = {label: index for index, label in enumerate(self.unique_labels)}

    def transform(self, y: Sequence[Any] | np.ndarray) -> np.ndarray:
        """
        Encode labels as integer indices.

        Parameters
        ----------
        y : Sequence[Any] or np.ndarray
            Labels to encode. Every label must be present in the vocabulary
            learned by :meth:`fit`.

        Returns
        -------
        np.ndarray
            Integer array with the index of each input label.

        Raises
        ------
        ValueError
            If the encoder has not been fitted yet, or if ``y`` contains one
            or more labels that were not seen during fitting.
        """
        if self.unique_labels is None:
            msg = "Label encoder has not been fit yet."
            raise ValueError(msg)
        missing = [label for label in y if label not in self.label_to_index]
        if missing:
            msg = f"Label encoder cannot transform unseen label(s): {missing!r}."
            raise ValueError(msg)
        return np.asarray([self.label_to_index[label] for label in y], dtype=int)

    def fit_transform(self, y: Sequence[Any] | np.ndarray) -> np.ndarray:
        """
        Fit the encoder to ``y`` and return the encoded labels.

        Parameters
        ----------
        y : Sequence[Any] or np.ndarray
            Labels to fit and encode.

        Returns
        -------
        np.ndarray
            Integer array with the index of each input label.
        """
        self.fit(y)
        return self.transform(y)

    def inverse_transform(self, y: Sequence[int] | np.ndarray) -> np.ndarray:
        """
        Decode integer indices back to the original labels.

        Parameters
        ----------
        y : Sequence[int] or np.ndarray
            Encoded integer indices, as produced by :meth:`transform`.

        Returns
        -------
        np.ndarray
            Array of the original labels, preserving their dtype.

        Raises
        ------
        ValueError
            If the encoder has not been fitted yet, or if ``y`` contains a code
            that is not an integer index in the fitted vocabulary.
        """
        if self.unique_labels is None:
            msg = "Label encoder has not been fit yet."
            raise ValueError(msg)
        codes = list(y)
        invalid = [code for code in codes if isinstance(code, bool) or not isinstance(code, (int, np.integer)) or not 0 <= int(code) < len(self.unique_labels)]
        if invalid:
            msg = f"Label encoder received invalid code(s) {invalid!r}; expected integer indices in [0, {len(self.unique_labels)})."
            raise ValueError(msg)
        return np.asarray([self.unique_labels[int(code)] for code in codes])
