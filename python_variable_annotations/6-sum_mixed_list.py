#!/usr/bin/env python3
"""Module with a type annotated function that adds ints and floats."""
from typing import List, Union


def sum_mixed_list(mxd_lst: List[Union[int, float]]) -> float:
    """Return the sum of the integers and floats in mxd_lst as a float."""
    return float(sum(mxd_lst))
