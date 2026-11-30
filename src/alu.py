"""Arithmetic/logic unit for the variant 7 POPCNT instruction."""

from specification import VALUE_LIMIT


def popcount(value):
    """Count set bits by clearing the lowest set bit on each iteration."""
    if type(value) is not int or not 0 <= value < VALUE_LIMIT:
        raise ValueError("POPCNT: требуется неотрицательное 27-битное число")
    count = 0
    while value:
        value &= value - 1
        count += 1
    return count
