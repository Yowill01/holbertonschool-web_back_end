#!/usr/bin/env python3
"""Module that defines an asynchronous generator of random numbers."""
import asyncio
import random
from typing import Generator


async def async_generator() -> Generator[float, None, None]:
    """Yield 10 random numbers between 0 and 10, waiting 1s before each."""
    for _ in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
