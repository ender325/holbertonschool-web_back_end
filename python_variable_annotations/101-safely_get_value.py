#!/usr/bin/env python3
"""Module with an annotated function that safely gets a dict value."""
from typing import Any, Mapping, TypeVar, Union

T = TypeVar('T')


def safely_get_value(dct: Mapping, key: Any,
                     default: Union[T, None] = None) -> Union[Any, T]:
    """Return the value of key in dct, or default if key is not there."""
    if key in dct:
        return dct[key]
    else:
        return default
