#!/usr/bin/env python3
"""Module with a coroutine that collects numbers with a comprehension."""
from typing import List

async_generator = __import__('0-async_generator').async_generator


async def async_comprehension() -> List[float]:
    """Return 10 random numbers using an async comprehension."""
    return [i async for i in async_generator()]
