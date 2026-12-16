"""Chinese remainder theorem."""

from collections.abc import Iterable
from math import gcd


def crt(remainders: Iterable[int], moduli: Iterable[int]) -> tuple[int, int]:
    """
    Find the number x with x % modulus == remainder for every pair.

    This answers questions like "when are all the buses / robots / ghosts lined up". The
    congruences are combined one by one. The moduli do not need to be coprime, as long as
    the congruences do not contradict each other.

    Parameters
    ----------
    remainders : Iterable[int]
        The remainder for each congruence.
    moduli : Iterable[int]
        The modulus for each congruence.

    Returns
    -------
    solution : int
        The smallest non-negative solution.
    period : int
        The solutions repeat after this many steps (the lcm of the moduli).

    Raises
    ------
    ValueError
        If there is no number that satisfies all congruences.
    """
    solution, period = 0, 1
    for remainder, modulus in zip(remainders, moduli, strict=True):
        common = gcd(period, modulus)
        if (remainder - solution) % common:
            raise ValueError("The congruences have no common solution.")

        # Find how many periods to add so the new congruence holds as well.
        step = modulus // common
        factor = (remainder - solution) // common * pow(period // common, -1, step)
        solution += period * (factor % step)
        period *= step

    return solution % period, period
