from collections import Counter
from fractions import Fraction
from itertools import product


def main():
    origin = (0, 0, 0)
    shell = [v for v in product((-1, 0, 1), repeat=3) if v != origin]
    squared_length = {v: sum(x*x for x in v) for v in shell}
    triangle_classes = Counter()

    for steps, expected in ((2, 26), (3, 264)):
        returns = 0
        for route in product(shell, repeat=steps):
            if any(sum(axis) != 0 for axis in zip(*route)):
                continue
            returns += 1
            if steps == 3:
                signature = tuple(sorted(squared_length[v] for v in route))
                triangle_classes[signature] += 1

        if returns != expected:
            raise SystemExit(f"{steps} steps: got {returns}, expected {expected}")

        share = Fraction(returns, len(shell)**steps)
        print(f"{steps} steps: {returns} ordered returns, share={share}")

    print("Squared link lengths | Ordered returns | Triangles through origin")
    for signature, count in sorted(triangle_classes.items()):
        if count % 2:
            raise SystemExit(f"Unpaired orientation in class {signature}")
        print(f"{signature} | {count} | {count // 2}")


if __name__ == "__main__":
    main()
