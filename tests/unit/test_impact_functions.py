from __future__ import annotations

import pytest

from gucm.impact.functions import tc_sigmoid_params


def test_tc_sigmoid_params_na() -> None:
    v_half, scale = tc_sigmoid_params("NA")
    assert v_half == 59.6
    assert scale == 0.11


def test_tc_sigmoid_params_unknown_region() -> None:
    with pytest.raises(ValueError, match="Unknown TC impact region"):
        tc_sigmoid_params("XX")
