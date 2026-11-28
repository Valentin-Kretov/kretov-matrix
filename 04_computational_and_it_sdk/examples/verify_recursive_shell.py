from fractions import Fraction
from itertools import product


def subdivide(parents):
    children = set()
    for px, py, pz in parents:
        for x, y, z in product((-1, 0, 1), repeat=3):
            if (x, y, z) != (0, 0, 0):
                children.add((3*px + x, 3*py + y, 3*pz + z))
    return children


def verify_pattern(cells, level):
    # Grid indices start at the lowest corner of the original cube.
    width = 3**level
    offset = (width - 1) // 2
    for index in product(range(width), repeat=3):
        digits = index
        retained = True
        for _ in range(level):
            local = tuple(i % 3 for i in digits)
            if local == (1, 1, 1):
                retained = False
                break
            digits = tuple(i // 3 for i in digits)
        centered = tuple(i - offset for i in index)
        if (centered in cells) != retained:
            raise SystemExit(f"Pattern mismatch at level {level}: {centered}")


def main():
    cells = {(0, 0, 0)}
    for level in range(1, 4):
        cells = subdivide(cells)
        if len(cells) != 26**level:
            raise SystemExit(f"Count mismatch at level {level}: {len(cells)}")
        verify_pattern(cells, level)
        side = Fraction(1, 3**level)
        volume = len(cells) * side**3
        print(f"Level {level}: cells={len(cells)}, side={side}, volume={volume}")


if __name__ == "__main__":
    main()
