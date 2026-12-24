import pytest

from discount import apply_discount


def test_normal_discount():
    assert apply_discount(200, 10) == 180.0


def test_zero_percent():
    assert apply_discount(100, 0) == 100


def test_full_discount():
    assert apply_discount(100, 100) == 0


def test_percent_above_100():
    with pytest.raises(ValueError):
        apply_discount(100, 150)
