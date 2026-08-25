from __future__ import annotations

import pytest

from behfin.distractors import CORRECT_KEY, OPTIONS
from behfin.experiment import (
    at_least_one_false_rejection,
    attrition_demo,
    bonferroni_alpha,
    observed_diff,
    would_have_been_diff,
)


def test_ten_uncorrected_tests_are_not_a_five_percent_family() -> None:
    p = at_least_one_false_rejection(10, 0.05)
    assert p == pytest.approx(1.0 - 0.95**10)
    assert p > 0.40
    assert bonferroni_alpha(10, 0.05) == 0.005


def test_treatment_correlated_attrition_can_manufacture_a_star() -> None:
    a = attrition_demo()
    assert observed_diff(a) == pytest.approx(1.0)
    assert would_have_been_diff(a) == pytest.approx(0.0)
    assert a.remain_treat / a.n0_treat < a.remain_ctrl / a.n0_ctrl


def test_distractors_are_ten_letters_one_key() -> None:
    assert list(OPTIONS) == list("ABCDEFGHIJ")
    assert CORRECT_KEY == "B"
    assert CORRECT_KEY in OPTIONS
