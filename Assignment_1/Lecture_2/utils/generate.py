# Imports necessary packages
from random import randint


# A function to generate random lists
def generate_random_list(
    n: int,
    start: int | None = None,
    end: int | None = None,
) -> list:

    # Checks if there is any start and end provided
    if start and end:
        return [randint(start, end) for _ in range(n)]
    else:
        return [randint(-10 * n, 10 * n) for _ in range(n)]


# A function to generate lists from range
def generate_list(start: int = 0, end: int = 10, step: int = 1):
    return [i for i in range(start, end, step)]
