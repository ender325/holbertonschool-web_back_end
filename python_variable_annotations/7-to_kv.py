#!/usr/bin/env python3
"""Module with a type annotated function that makes a key and square tuple."""
from typing import Tuple, Union


def to_kv(k: str, v: Union[int, float]) -> Tuple[str, float]:
    """Return a tuple with the string k and the square of v."""
    return (k, v ** 2)
