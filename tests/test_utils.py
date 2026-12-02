"""Tests for the label encoder and the validation helpers in ``enoppy.utils``."""

from __future__ import annotations

from typing import Any, cast

import numpy as np
import pytest

from enoppy.paper_based.moeosma_2023 import SpringProblem
from enoppy.paper_based.pdo_2022 import ReinforcedConcreateBeamProblem
from enoppy.utils import (
    LabelEncoder,
    check_bool,
    check_float,
    check_int,
    check_str,
    check_tuple_float,
    check_tuple_int,
    is_in_bound,
    is_str_in_list,
)
from enoppy.utils.encoder import LabelEncoder as ModuleLabelEncoder
from enoppy.utils.validator import is_in_bound as module_is_in_bound


def test_public_surface_reexports_the_module_objects() -> None:
    """The package re-exports the exact objects defined in the submodules."""
    assert LabelEncoder is ModuleLabelEncoder
    assert is_in_bound is module_is_in_bound


# --------------------------------------------------------------------------- #
# LabelEncoder
# --------------------------------------------------------------------------- #


def test_fit_sorts_a_string_vocabulary() -> None:
    """Fitting strings stores them in ascending order with their indices."""
    encoder = LabelEncoder()
    encoder.fit(["b", "a", "c", "a"])
    assert encoder.unique_labels is not None
    assert encoder.unique_labels.tolist() == ["a", "b", "c"]
    assert encoder.label_to_index == {"a": 0, "b": 1, "c": 2}


def test_fit_sorts_an_integer_vocabulary() -> None:
    """Fitting integers sorts them numerically, not by input order."""
    encoder = LabelEncoder()
    encoder.fit([10, 2, 2, 5])
    assert encoder.unique_labels is not None
    assert encoder.unique_labels.tolist() == [2, 5, 10]
    assert encoder.label_to_index == {2: 0, 5: 1, 10: 2}


def test_fit_returns_none() -> None:
    """Fitting mutates the encoder in place and returns nothing."""
    encoder = LabelEncoder()
    result = cast("Any", encoder.fit)(["a", "b"])
    assert result is None


def test_fit_transform_maps_labels_to_sorted_indices() -> None:
    """The classic example maps ``["b", "a", "b"]`` to ``[1, 0, 1]``."""
    assert LabelEncoder().fit_transform(["b", "a", "b"]).tolist() == [1, 0, 1]


def test_inverse_transform_round_trips() -> None:
    """Encoding and decoding returns the original labels."""
    encoder = LabelEncoder()
    labels = ["b", "a", "c", "b"]
    codes = encoder.fit_transform(labels)
    assert encoder.inverse_transform(codes).tolist() == labels
    assert encoder.inverse_transform([1, 0, 1]).tolist() == ["b", "a", "b"]


def test_transform_accepts_lists_and_arrays() -> None:
    """List and ndarray input produce the same integer codes."""
    encoder = LabelEncoder()
    encoder.fit(["a", "b", "c"])
    from_list = encoder.transform(["c", "a", "b"])
    from_array = encoder.transform(np.array(["c", "a", "b"]))
    assert from_list.tolist() == [2, 0, 1]
    assert from_array.tolist() == [2, 0, 1]
    assert np.issubdtype(from_list.dtype, np.integer)


def test_transform_rejects_unseen_labels() -> None:
    """A label absent from the fitted vocabulary is a hard error."""
    encoder = LabelEncoder()
    encoder.fit(["a", "b"])
    with pytest.raises(ValueError, match="unseen label"):
        encoder.transform(["a", "z"])


def test_transform_rejects_unfitted_encoder() -> None:
    """Transforming before fitting raises a clear error."""
    with pytest.raises(ValueError, match="not been fit"):
        LabelEncoder().transform(["a"])


def test_inverse_transform_rejects_unfitted_encoder() -> None:
    """Inverting before fitting raises a clear error."""
    with pytest.raises(ValueError, match="not been fit"):
        LabelEncoder().inverse_transform([0])


@pytest.mark.parametrize("code", [-1, 3, 1.0, True])
def test_inverse_transform_rejects_invalid_codes(code: Any) -> None:
    """Only integer indices inside the vocabulary are accepted."""
    encoder = LabelEncoder()
    encoder.fit(["a", "b", "c"])
    with pytest.raises(ValueError, match="invalid code"):
        encoder.inverse_transform([code])


def test_empty_input_is_valid() -> None:
    """Fitting, encoding and decoding an empty input all succeed."""
    encoder = LabelEncoder()
    assert encoder.fit_transform([]).tolist() == []
    assert encoder.transform([]).tolist() == []
    assert encoder.inverse_transform([]).tolist() == []


def test_inverse_transform_preserves_string_dtype() -> None:
    """Decoding strings returns a string array."""
    encoder = LabelEncoder()
    encoder.fit(["b", "a"])
    decoded = encoder.inverse_transform([0, 1])
    assert decoded.dtype.kind == "U"
    assert decoded.tolist() == ["a", "b"]


def test_inverse_transform_preserves_integer_dtype() -> None:
    """Decoding integer labels returns an integer array."""
    encoder = LabelEncoder()
    encoder.fit([3, 1])
    decoded = encoder.inverse_transform([0, 1])
    assert np.issubdtype(decoded.dtype, np.integer)
    assert decoded.tolist() == [1, 3]


@pytest.mark.parametrize(
    ("labels", "name"),
    [
        (SpringProblem.WIRE, "SpringProblem.WIRE"),
        (ReinforcedConcreateBeamProblem.AREAS, "ReinforcedConcreateBeamProblem.AREAS"),
    ],
)
def test_encoder_reproduces_the_problem_tuple_index_mapping(labels: tuple[float, ...], name: str) -> None:
    """Encoding the refactor's candidate tuples yields their positional indices."""
    encoder = LabelEncoder()
    codes = encoder.fit_transform(list(labels))
    assert codes.tolist() == list(range(len(labels))), name
    for index, value in enumerate(labels):
        assert encoder.inverse_transform([index])[0] == value, f"{name}[{index}]"


# --------------------------------------------------------------------------- #
# is_in_bound / is_str_in_list
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize("bound", [(0.0, 1.0), [0.0, 1.0]])
@pytest.mark.parametrize("value", [0.0, 0.5, 1.0])
def test_is_in_bound_is_inclusive(value: float, bound: Any) -> None:
    """Both endpoints are inside, for tuple and list bounds alike."""
    assert is_in_bound(value, bound)


@pytest.mark.parametrize("bound", [(0.0, 1.0), [0.0, 1.0]])
@pytest.mark.parametrize("value", [-0.1, 1.1])
def test_is_in_bound_rejects_values_outside(value: float, bound: Any) -> None:
    """Values strictly below or above the endpoints are outside."""
    assert not is_in_bound(value, bound)


@pytest.mark.parametrize(
    ("value", "bound"),
    [(np.inf, (-np.inf, np.inf)), (-np.inf, (-np.inf, np.inf)), (5.0, (0.0, np.inf)), (np.inf, (0.0, np.inf)), (-np.inf, (-np.inf, 0.0))],
)
def test_is_in_bound_supports_infinite_endpoints(value: float, bound: tuple[float, float]) -> None:
    """Infinite endpoints behave as unbounded on that side."""
    assert is_in_bound(value, bound)


def test_is_in_bound_rejects_a_reversed_bound() -> None:
    """A lower endpoint above the upper one is never satisfied."""
    assert not is_in_bound(0.5, (1.0, 0.0))
    assert not is_in_bound(1.0, [1.0, 0.0])


def test_is_str_in_list_finds_a_member() -> None:
    """A string contained in the list is found."""
    assert is_str_in_list("a", ["a", "b"])
    assert not is_str_in_list("c", ["a", "b"])


@pytest.mark.parametrize("candidate", [None, ("a", "b"), "a"])
def test_is_str_in_list_rejects_non_lists(candidate: Any) -> None:
    """``None``, tuples and strings are not accepted as the candidate list."""
    assert not is_str_in_list("a", candidate)


def test_is_str_in_list_rejects_a_non_string_value() -> None:
    """A non-string value is never considered a member."""
    value: Any = 1
    assert not is_str_in_list(value, ["a", 1])


# --------------------------------------------------------------------------- #
# check_int / check_float / check_str / check_bool
# --------------------------------------------------------------------------- #


def test_check_int_accepts_numpy_integers() -> None:
    """NumPy integer scalars count as integers, like the ``_validate`` helpers."""
    assert check_int("n", np.int64(3)) == 3  # type: ignore[arg-type]


def test_check_float_accepts_numpy_floats() -> None:
    """NumPy floating scalars count as real numbers."""
    assert check_float("x", np.float32(1.5)) == pytest.approx(1.5)  # type: ignore[arg-type]


def test_tuple_helpers_accept_numpy_scalars() -> None:
    """The sequence helpers accept NumPy integer and floating scalars."""
    assert check_tuple_int("xs", (np.int64(1), np.int64(2))) == (1, 2)  # type: ignore[arg-type]
    assert check_tuple_float("xs", (np.float32(1.5), np.int64(2))) == (1.5, 2.0)  # type: ignore[arg-type]


def test_check_tuple_float_returns_canonical_floats() -> None:
    """A valid sequence comes back as ``tuple[float, ...]``, not a mixed tuple."""
    result = check_tuple_float("xs", (1, 2))
    assert result == (1.0, 2.0)
    assert all(isinstance(item, float) for item in result)


def test_check_int_accepts_an_integral_float() -> None:
    """``3.0`` is accepted and returned as a real ``int``."""
    result = check_int("n", 3.0)
    assert result == 3
    assert isinstance(result, int)


@pytest.mark.parametrize("value", [3.5, True, "3"])
def test_check_int_rejects_non_integers(value: Any) -> None:
    """Fractional floats, booleans and strings are rejected."""
    with pytest.raises(ValueError, match="'n' must be an integer"):
        check_int("n", value)


def test_check_int_honours_inclusive_bounds() -> None:
    """Both endpoints of the optional bound are allowed."""
    assert check_int("n", 0, (0, 5)) == 0
    assert check_int("n", 5.0, (0, 5)) == 5
    with pytest.raises(ValueError, match="'n' must be an integer within"):
        check_int("n", 6, (0, 5))


def test_check_float_casts_integers() -> None:
    """An integer is returned as ``float``."""
    result = check_float("x", 2)
    assert result == 2.0
    assert isinstance(result, float)


@pytest.mark.parametrize("value", [True, "2.0"])
def test_check_float_rejects_non_numbers(value: Any) -> None:
    """Booleans and strings are not numbers."""
    with pytest.raises(ValueError, match="'x' must be a float"):
        check_float("x", value)


def test_check_float_honours_inclusive_bounds() -> None:
    """Both endpoints of the optional bound are allowed."""
    assert check_float("x", 0.0, (0.0, 1.0)) == 0.0
    assert check_float("x", 1, (0.0, 1.0)) == 1.0
    with pytest.raises(ValueError, match="'x' must be a float within"):
        check_float("x", 1.5, (0.0, 1.0))


def test_check_str_without_allowed_values() -> None:
    """Any string passes when no allowed collection is supplied."""
    assert check_str("mode", "fast") == "fast"


def test_check_str_with_allowed_values() -> None:
    """Only the listed strings pass when an allowed collection is supplied."""
    assert check_str("mode", "fast", ("fast", "slow")) == "fast"
    with pytest.raises(ValueError, match="'mode' must be a string"):
        check_str("mode", "medium", ("fast", "slow"))


def test_check_str_rejects_non_strings() -> None:
    """A non-string value is rejected with the supplied name."""
    value: Any = 3
    with pytest.raises(ValueError, match="'mode' must be a string"):
        check_str("mode", value)


def test_check_bool_accepts_both_values_by_default() -> None:
    """Both booleans pass the default ``(True, False)`` bound."""
    assert check_bool("flag", True) is True  # noqa: FBT003
    assert check_bool("flag", False) is False  # noqa: FBT003


def test_check_bool_honours_a_restricted_bound() -> None:
    """A restricted bound only allows the listed boolean."""
    assert check_bool("flag", True, (True,)) is True  # noqa: FBT003
    with pytest.raises(ValueError, match="'flag' must be a boolean"):
        check_bool("flag", False, (True,))  # noqa: FBT003


def test_check_bool_rejects_non_booleans() -> None:
    """A truthy integer is not a boolean."""
    value: Any = 1
    with pytest.raises(ValueError, match="'flag' must be a boolean"):
        check_bool("flag", value)


# --------------------------------------------------------------------------- #
# check_tuple_int / check_tuple_float
# --------------------------------------------------------------------------- #


def test_check_tuple_int_accepts_a_single_item() -> None:
    """A length-one tuple is valid."""
    assert check_tuple_int("xs", (5,)) == (5,)


def test_check_tuple_int_accepts_a_valid_sequence() -> None:
    """A multi-item tuple passes and list input is returned as a tuple."""
    assert check_tuple_int("xs", (1, 2, 3)) == (1, 2, 3)
    assert check_tuple_int("xs", [1, 2]) == (1, 2)


def test_check_tuple_int_honours_per_item_bounds() -> None:
    """Each item is checked against its own inclusive bound."""
    assert check_tuple_int("xs", (0, 5), [(0, 5), (0, 5)]) == (0, 5)


@pytest.mark.parametrize("value", [(), [], "abc"])
def test_check_tuple_int_rejects_non_sequences(value: Any) -> None:
    """Empty and non-sequence input is rejected."""
    with pytest.raises(ValueError, match="'xs' must be a non-empty tuple or list"):
        check_tuple_int("xs", value)


@pytest.mark.parametrize("value", [(1.5,), (True,), ("1",)])
def test_check_tuple_int_rejects_non_integer_items(value: Any) -> None:
    """Floats, booleans and strings are not integer items."""
    with pytest.raises(ValueError, match="'xs' must contain integers"):
        check_tuple_int("xs", value)


def test_check_tuple_int_rejects_a_bounds_length_mismatch() -> None:
    """The number of bounds must match the number of items."""
    with pytest.raises(ValueError, match="'xs' has length 2"):
        check_tuple_int("xs", (1, 2), [(0, 5)])


def test_check_tuple_int_rejects_out_of_bound_items() -> None:
    """An item outside its bound is reported with the name."""
    with pytest.raises(ValueError, match="'xs' has item"):
        check_tuple_int("xs", (1, 9), [(0, 5), (0, 5)])


def test_check_tuple_float_accepts_a_single_item() -> None:
    """A length-one sequence is valid."""
    assert check_tuple_float("xs", (1.5,)) == (1.5,)


def test_check_tuple_float_accepts_a_valid_sequence() -> None:
    """A multi-item sequence passes and list input is returned as a tuple."""
    assert check_tuple_float("xs", (1.0, 2.5)) == (1.0, 2.5)
    assert check_tuple_float("xs", [1, 2.5]) == (1, 2.5)


def test_check_tuple_float_honours_per_item_bounds() -> None:
    """Each item is checked against its own inclusive bound."""
    assert check_tuple_float("xs", (0.0, 1.0), [(0.0, 1.0), (0.0, 1.0)]) == (0.0, 1.0)


@pytest.mark.parametrize("value", [(), [], "abc"])
def test_check_tuple_float_rejects_non_sequences(value: Any) -> None:
    """Empty and non-sequence input is rejected."""
    with pytest.raises(ValueError, match="'xs' must be a non-empty tuple or list"):
        check_tuple_float("xs", value)


@pytest.mark.parametrize("value", [("1.0",), (True,), (None,)])
def test_check_tuple_float_rejects_non_number_items(value: Any) -> None:
    """Strings, booleans and ``None`` are not numbers."""
    with pytest.raises(ValueError, match="'xs' must contain numbers"):
        check_tuple_float("xs", value)


def test_check_tuple_float_rejects_a_bounds_length_mismatch() -> None:
    """The number of bounds must match the number of items."""
    with pytest.raises(ValueError, match="'xs' has length 2"):
        check_tuple_float("xs", (1.0, 2.0), [(0.0, 5.0)])


def test_check_tuple_float_rejects_out_of_bound_items() -> None:
    """An item outside its bound is reported with the name."""
    with pytest.raises(ValueError, match="'xs' has item"):
        check_tuple_float("xs", (1.0, 9.0), [(0.0, 5.0), (0.0, 5.0)])
