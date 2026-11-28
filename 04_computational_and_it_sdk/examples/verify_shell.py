from fractions import Fraction
from itertools import product


def main():
    shell = [v for v in product((-1, 0, 1), repeat=3) if v != (0, 0, 0)]
    share = Fraction(1, len(shell))
    radial = [Fraction(0) for _ in range(3)]
    axial_second = diagonal_second = Fraction(0)
    axial_fourth = diagonal_fourth = Fraction(0)

    for x, y, z in shell:
        radius_squared = x*x + y*y + z*z
        radial[radius_squared - 1] += share

        # Squared projections onto (1,0,0) and (1,1,0)/sqrt(2).
        axial_sq = x*x
        diagonal_sq = Fraction((x + y)**2, 2)
        axial_second += share * axial_sq
        diagonal_second += share * diagonal_sq
        axial_fourth += share * axial_sq**2
        diagonal_fourth += share * diagonal_sq**2

    results = [
        ("Shell sites", len(shell), 26),
        ("Face share", radial[0], Fraction(3, 13)),
        ("Edge share", radial[1], Fraction(6, 13)),
        ("Vertex share", radial[2], Fraction(4, 13)),
        ("Axial second moment", axial_second, Fraction(9, 13)),
        ("Diagonal second moment", diagonal_second, Fraction(9, 13)),
        ("Axial fourth moment", axial_fourth, Fraction(9, 13)),
        ("Diagonal fourth moment", diagonal_fourth, Fraction(27, 26)),
    ]
    for label, actual, expected in results:
        if actual != expected:
            raise SystemExit(f"{label}: got {actual}, expected {expected}")
        print(f"{label}: {actual}")


if __name__ == "__main__":
    main()
