#!/usr/bin/env python3
"""Module with a type annotated function that adds a list of floats."""
from typing import List


def sum_list(input_list: List[float]) -> float:
    """Return the sum of the floats in input_list as a float."""
    return float(sum(input_list))
