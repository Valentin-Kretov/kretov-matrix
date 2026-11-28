from itertools import permutations, product


def cross(a, b):
    ax, ay, az = a
    bx, by, bz = b
    return (ay*bz - az*by, az*bx - ax*bz, ax*by - ay*bx)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    edges = [
        v for v in product((-1, 0, 1), repeat=3)
        if sum(i*i for i in v) == 2
    ]
    states = [
        (u, v) for u, v in product(edges, repeat=2)
        if sum(a*b for a, b in zip(u, v)) == -1
    ]
    require(len(states) == 48, "Unexpected state count")

    encodings = set()
    normals = set()
    checks = 0

    for u, v in states:
        n = cross(u, v)
        w = tuple(-a-b for a, b in zip(u, v))
        encodings.add((v, n))
        normals.add(n)

        require(w in edges and cross(v, w) == cross(w, u) == n,
                f"Closure or orientation failed for {(u, v)}")

        # Compare doubled vectors so reconstruction uses only integers.
        t = cross(v, n)
        require(all(2*a == h-b and 2*c == -h-b
                    for a, b, c, h in zip(u, v, w, t)),
                f"Reconstruction failed for {(u, v)}")

        reverse = cross(tuple(-b for b in v), tuple(-a for a in u))
        require(reverse == tuple(-i for i in n),
                f"Reversal failed for {(u, v)}")

        # Every cubic symmetry permutes axes and assigns each axis a sign.
        for p in permutations(range(3)):
            inversions = sum(p[i] > p[j] for i in range(3)
                             for j in range(i + 1, 3))
            for signs in product((-1, 1), repeat=3):
                det = (-1)**inversions * signs[0] * signs[1] * signs[2]
                gu = tuple(s*u[i] for s, i in zip(signs, p))
                gv = tuple(s*v[i] for s, i in zip(signs, p))
                expected = tuple(det*s*n[i] for s, i in zip(signs, p))
                require(cross(gu, gv) == expected,
                        f"Symmetry failed for {(u, v, p, signs)}")
                checks += 1

    require(len(encodings) == len(states), "Two histories share an encoding")
    require(normals == set(product((-1, 1), repeat=3)), "Wrong normal set")

    print(f"Ordered states: {len(states)}")
    print(f"Distinct (last step, normal) encodings: {len(encodings)}")
    print(f"Signed normals: {len(normals)}")
    print(f"State-symmetry checks: {checks}")


if __name__ == "__main__":
    main()
