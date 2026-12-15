#!/usr/bin/env python3
"""Module with a function that makes a multiplier function."""
from typing import Callable


def make_multiplier(multiplier: float) -> Callable[[float], float]:
    """Return a function that multiplies a float by multiplier."""
    def multiply(n: float) -> float:
        """Return n multiplied by multiplier."""
        return n * multiplier
    return multiply
