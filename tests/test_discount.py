import pytest

from discount import apply_discount


@pytest.mark.parametrize(
    ("price", "percent", "expected"),
    [
        (200, 10, 180.0),
        (50, 20, 40.0),  # "price - 2 * percent" passes the case above but fails here
        (100, 0, 100),
        (100, 100, 0),
        (9.99, 15, 8.49),  # exact value is 8.4915, so rounding is really checked
    ],
)
def test_discount_value(price, percent, expected):
    assert apply_discount(price, percent) == expected


@pytest.mark.parametrize("percent", [-0.01, -5, 100.01, 150])
def test_percent_out_of_range(percent):
    with pytest.raises(ValueError, match=r"^percent out of range$"):
        apply_discount(100, percent)


def test_negative_price_is_current_behaviour_only():
    # The contract is silent on negative prices; this records behaviour, not a rule.
    assert apply_discount(-100, 10) == -90.0
