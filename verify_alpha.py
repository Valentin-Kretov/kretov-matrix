"""Verify balanced ternary readings and the proposed inverse-alpha formula.

Run with Python 3.11 or later:
    python verify_alpha.py

Reference: 2022 CODATA recommended inverse fine-structure constant.
https://physics.nist.gov/cgi-bin/cuu/Value?alphinv
"""

from decimal import Decimal, localcontext
from fractions import Fraction
from math import floor


def fractional_trits(value, places):
    """Read fractional trits relative to the nearest integer."""
    integer = floor(value + Fraction(1, 2))
    residual = value - integer
    partial = Fraction(integer)
    symbols = {-1: "-", 0: "0", 1: "+"}
    digits = []

    for place in range(1, places + 1):
        residual *= 3
        digit = floor(residual + Fraction(1, 2))
        residual -= digit
        partial += Fraction(digit, 3**place)
        digits.append(symbols[digit])

    assert value == partial + residual / 3**places
    assert abs(value - partial) <= Fraction(1, 2 * 3**places)
    return "".join(digits)


def compute_formula(precision):
    """Evaluate the static term, two feedback steps, and the series limit."""
    with localcontext() as context:
        context.prec = precision
        delta = 3 - Decimal(26).ln() / Decimal(3).ln()
        cross_check = (Decimal(27) / 26).ln() / Decimal(3).ln()
        assert abs(delta - cross_check) < Decimal(10) ** (2 - precision)

        ratio = Decimal(1) / 26
        return {
            "Static": 137 + delta,
            "First feedback": 137 + delta * (1 + ratio),
            "Second feedback": 137 + delta * (1 + ratio + ratio**2),
            "Infinite feedback": 137 + delta * Decimal(26) / 25,
        }


def main():
    print("Three starting phases of the same repeating cycle")
    for pattern, numerator in (("00+", 1), ("0+0", 3), ("+00", 9)):
        value = Fraction(numerator, 26)
        assert fractional_trits(value, 24) == pattern * 8
        print(f"  {pattern} repeating = {value}")

    reference = Decimal("137.035999177")
    uncertainty = Decimal("0.000000021")
    values = compute_formula(90)
    lower_precision = compute_formula(60)

    print("\nInverse-alpha audit")
    for name, value in values.items():
        assert abs(value - lower_precision[name]) < Decimal("1e-56")
        digits = fractional_trits(Fraction(value), 12)
        gap = reference - value
        print(f"  {name:18} {value:.12f}  {digits}  gap {gap:.12f}")

    print("\nBalanced ternary readings of the comparison values")
    for name, value in (
        ("Rounded input", Decimal("137.036")),
        ("CODATA central", reference),
        ("CODATA minus 1u", reference - uncertainty),
        ("CODATA plus 1u", reference + uncertainty),
    ):
        digits = fractional_trits(Fraction(value), 12)
        print(f"  {name:18} {value}  {digits}")

    # A fixed prefix occupies one interval. Matching endpoint prefixes
    # therefore establish the prefix throughout the uncertainty interval.
    for endpoint in (reference - uncertainty, reference + uncertainty):
        assert fractional_trits(Fraction(endpoint), 7) == "00+00-+"

    for name in ("First feedback", "Second feedback", "Infinite feedback"):
        assert fractional_trits(Fraction(values[name]), 7) == "00+00-0"

    assert values["Infinite feedback"] < reference - uncertainty
    print("\nAll checks passed.")
    print("Seventh fractional trit: feedback formula 0, CODATA reading +.")


if __name__ == "__main__":
    main()
