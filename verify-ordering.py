"""Verify cyclic window laws and ordered phase products using the standard library.

Run: python verify-ordering.py
Run with --swap-control to exchange two slots in the second word. The same
verification must then fail, although both symbol histograms are preserved.
"""

import argparse
import cmath
import math
from collections import Counter
from fractions import Fraction


FIRST = "0020131011"
SECOND = "0020110131"
INVERSE = {"0": "1", "1": "0", "2": "3", "3": "2"}


def windows(period, width):
    """Count one cyclic window per start. All widths used here are at most a period."""
    doubled = period + period
    return Counter(doubled[i:i + width] for i in range(len(period)))


def check_windows(first, second, stretch):
    a, b = ("".join(symbol * stretch for symbol in word) for word in (first, second))
    boundary = 2 * stretch + 2
    for width in range(1, boundary + 1):
        left, right = windows(a, width), windows(b, width)
        if width < boundary and left != right:
            raise ValueError(f"window laws differ too early: stretch={stretch}, width={width}")
    distance = Fraction(sum(abs(left[w] - right[w]) for w in left.keys() | right.keys()),
                        2 * len(a))
    if distance != Fraction(4, 10 * stretch):
        raise ValueError(f"unexpected total variation at width {boundary}: {distance}")
    witness = "2" + "0" * stretch + "1" * stretch + "3"
    if (left[witness], right[witness]) != (1, 0):
        raise ValueError(f"unexpected boundary counts for {witness}")
    return boundary, distance


def reduce_word(word):
    """Cancel adjacent inverse pairs. Digits stand for X, X^-1, Y, Y^-1."""
    stack = []
    for symbol in word:
        if stack and stack[-1] == INVERSE[symbol]:
            stack.pop()
        else:
            stack.append(symbol)
    return "".join(stack)


def operator_distance(word, theta, axis_b):
    """Frobenius distance to I of a one-qutrit period, acting on column vectors."""
    axis_a = (0, 0, 1)
    distance_squared = 0.0
    for column in range(3):
        initial = tuple(int(i == column) for i in range(3))
        state = initial
        for symbol in word:
            axis = axis_a if symbol in "01" else axis_b
            sign = 1 if symbol in "02" else -1
            overlap = sum(v.conjugate() * s for v, s in zip(axis, state))
            change = (cmath.exp(-8j * sign * theta) - 1) * overlap
            state = tuple(s + v * change for v, s in zip(axis, state))
        distance_squared += sum(abs(s - t) ** 2 for s, t in zip(state, initial))
    return math.sqrt(distance_squared)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--swap-control", action="store_true",
                        help="swap slots 0 and 2 of the second word to demonstrate detection")
    args = parser.parse_args()
    second = SECOND
    if args.swap_control:
        slots = list(second)
        slots[0], slots[2] = slots[2], slots[0]
        second = "".join(slots)

    for stretch in (1, 2, 4, 8):
        width, distance = check_windows(FIRST, second, stretch)
        # A change of cyclic origin in either word must preserve its window laws.
        check_windows(FIRST[1:] + FIRST[:1], second[3:] + second[:3], stretch)
        print(f"stretch={stretch}   first difference={width}   TV={distance}")

    # Earlier listed pulses act first. Matrix products therefore read right to left.
    for label, words, expected in (
        ("written order", (FIRST, second), ("", "002131")),
        ("chronological matrix product", (FIRST[::-1], second[::-1]), ("", "131200")),
    ):
        reduced = tuple(reduce_word(word) for word in words)
        if reduced != expected:
            raise ValueError(f"{label}: observed reductions {reduced}, expected {expected}")
        print(f"{label}: I, {reduced[1]}   (0=X, 1=X^-1, 2=Y, 3=Y^-1)")

    # Each computational coordinate of this Fourier axis has squared modulus 1/3.
    omega = cmath.exp(2j * math.pi / 3)
    fourier_axis = tuple(omega ** k / math.sqrt(3) for k in range(3))
    theta = math.acos(0.997)
    for label, axis in (("Fourier", fourier_axis), ("orthogonal", (1, 0, 0))):
        d1, d2 = (operator_distance(word, theta, axis) for word in (FIRST, second))
        if not (d1 < 1e-12 and (d2 > 1e-6 if label == "Fourier" else d2 < 1e-12)):
            raise ValueError(f"one-qutrit operator check for {label} axes: {d1}, {d2}")
        print(f"{label} axes, one-qutrit Frobenius distances to I: {d1:.9g}, {d2:.9g}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        raise SystemExit(f"FAIL: {error}")
