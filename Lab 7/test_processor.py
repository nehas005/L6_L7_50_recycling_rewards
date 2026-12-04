"""Hypothesis properties for the three Lab 7 processor functions.

Install test dependencies with: python -m pip install hypothesis pytest
Run with: python -m pytest -q test_processor.py
"""

import math

import pytest
from hypothesis import given, settings, strategies as st

from processor import collection_accepted, reward_points, slot_status


BAD_NUMBER = st.one_of(
    st.none(), st.booleans(), st.text(), st.floats(max_value=-0.000001),
    st.just(float("nan")), st.just(float("inf")), st.just(float("-inf")),
    st.lists(st.integers(), max_size=3),
)
VALID_WEIGHT = st.floats(min_value=0, max_value=1000, allow_nan=False, allow_infinity=False)


@settings(max_examples=100, deadline=None)
@given(material=st.sampled_from(["paper", "plastic", "metal"]), weight=VALID_WEIGHT,
       bonus=st.booleans())
def test_reward_points_are_nonnegative_for_valid_inputs(material, weight, bonus):
    result = reward_points(material, weight, bonus)
    assert isinstance(result, (int, float))
    assert result >= 0
    assert not isinstance(result, float) or math.isfinite(result)


@settings(max_examples=100, deadline=None)
@given(material=st.one_of(st.none(), st.integers(), st.text().filter(lambda x: x not in
       {"paper", "plastic", "metal"}), st.lists(st.text(), max_size=2)))
def test_reward_points_reject_invalid_material(material):
    with pytest.raises(ValueError):
        reward_points(material, 10, False)


@settings(max_examples=100, deadline=None)
@given(weight=BAD_NUMBER)
def test_all_functions_reject_malformed_numeric_inputs(weight):
    with pytest.raises(ValueError):
        reward_points("paper", weight, False)
    with pytest.raises(ValueError):
        collection_accepted(weight, 1, False)
    with pytest.raises(ValueError):
        slot_status(weight, True, False)


@settings(max_examples=100, deadline=None)
@given(bags=st.one_of(st.none(), st.booleans(), st.floats(allow_nan=True),
                      st.text(), st.integers(max_value=-1)))
def test_collection_rejects_invalid_bag_counts(bags):
    with pytest.raises(ValueError):
        collection_accepted(10, bags, False)


@settings(max_examples=100, deadline=None)
@given(morning=st.booleans(), holiday=st.booleans(),
       minutes=st.floats(min_value=0, max_value=10000, allow_nan=False, allow_infinity=False))
def test_slot_status_always_returns_a_documented_state(morning, holiday, minutes):
    assert slot_status(minutes, morning, holiday) in {"open", "late", "missed"}


@settings(max_examples=100, deadline=None)
@given(flag=st.one_of(st.none(), st.integers(), st.text(), st.lists(st.booleans(), max_size=2)))
def test_boolean_flags_are_strictly_validated(flag):
    with pytest.raises(ValueError):
        reward_points("paper", 10, flag)
    with pytest.raises(ValueError):
        collection_accepted(10, 1, flag)
    with pytest.raises(ValueError):
        slot_status(10, flag, False)
