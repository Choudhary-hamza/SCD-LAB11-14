def apply_discount(price, percent):
    """Return price reduced by percent, rounded to 2 decimals.

    Args:
        price: Original price. Negative values are not rejected; the contract
            does not say what they mean.
        percent: Discount from 0 to 100, both ends included.

    Raises:
        ValueError: If percent is below 0 or above 100.
    """
    if percent < 0 or percent > 100:
        raise ValueError('percent out of range')
    return round(price * (1 - percent / 100), 2)
