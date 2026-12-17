"""Directed camera moves expressed in the same world units as the actors."""

from math import sin, pi
from film import ease


def move(cue, fraction, name, start, end):
    """Focus start and end are (x, y, magnification)."""
    x, y, a = start
    X, Y, b = end
    return cue, fraction, name, (x + X) / 2, (y + Y) / 2, a, b, X - x, Y - y


def travel(u, mode="glide"):
    if mode == "glide":
        return 0.27 * u + 0.73 * ease(u)
    if mode == "catch":
        return ease((u - 0.15) / 0.65)
    if mode == "settle":
        return 1 - (1 - u) ** 3
    if mode == "follow":
        return u
    if mode == "hold":
        return 0.5
    raise ValueError(f"Unknown camera timing {mode}")
