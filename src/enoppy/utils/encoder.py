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
    """Encode categorical features as integer labels."""

    def __init__(self) -> None:
        self.unique_labels: np.ndarray | None = None
        self.label_to_index: dict[Any, int] = {}

    def fit(self, y: Sequence[Any] | np.ndarray) -> None:
        """
        Fit label encoder to a given set of labels.

        Parameters
        ----------
        y : array-like
            Labels to encode.
        """
        self.unique_labels = np.unique(y)
        self.label_to_index = {label: i for i, label in enumerate(self.unique_labels)}

    def transform(self, y: Sequence[Any] | np.ndarray) -> np.ndarray:
        """
        Transform labels to encoded integer labels.

        Parameters
        ----------
        y : array-like
            Labels to encode.

        Returns
        -------
        encoded_labels : array-like
            Encoded integer labels.
        """
        if self.unique_labels is None:
            msg = "Label encoder has not been fit yet."
            raise ValueError(msg)
        return np.array([self.label_to_index[label] for label in y])

    def fit_transform(self, y: Sequence[Any] | np.ndarray) -> np.ndarray:
        """Fit label encoder and return encoded labels.

        Parameters
        ----------
        y : array-like of shape (n_samples,)
            Target values.

        Returns
        -------
        y : array-like of shape (n_samples,)
            Encoded labels.
        """
        self.fit(y)
        return self.transform(y)

    def inverse_transform(self, y: Sequence[Any] | np.ndarray) -> np.ndarray:
        """
        Transform integer labels to original labels.

        Parameters
        ----------
        y : array-like
            Encoded integer labels.

        Returns
        -------
        original_labels : array-like
            Original labels.
        """
        if self.unique_labels is None:
            msg = "Label encoder has not been fit yet."
            raise ValueError(msg)
        return np.array([self.unique_labels[i] if i in self.label_to_index.values() else "unknown" for i in y])
