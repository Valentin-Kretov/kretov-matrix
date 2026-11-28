from itertools import combinations, product
from random import Random


def recognize(nodes, edges):
    """Return ternary coordinates in one admissible frame, or raise ValueError."""
    neighbors = {node: set() for node in nodes}
    if len(neighbors) != 26:
        raise ValueError("Expected 26 distinct elements")

    for a, b in edges:
        if a == b or a not in neighbors or b not in neighbors:
            raise ValueError("Invalid edge")
        if b in neighbors[a]:
            raise ValueError("Duplicate edge")
        neighbors[a].add(b)
        neighbors[b].add(a)

    corners = {v for v in neighbors if len(neighbors[v]) == 3}
    faces = {
        v for v in neighbors
        if len(neighbors[v]) == 4 and not (neighbors[v] & corners)
    }
    if len(corners) != 8 or len(faces) != 6:
        raise ValueError("Wrong corner or face count")

    # Axis order and sign only choose a coordinate frame.
    remaining = faces.copy()
    axes = []
    while remaining:
        a = remaining.pop()
        opposites = {
            b for b in faces
            if b != a and neighbors[a].isdisjoint(neighbors[b])
        }
        if len(opposites) != 1 or not opposites <= remaining:
            raise ValueError("Opposite faces do not form three pairs")
        b = opposites.pop()
        remaining.remove(b)
        axes.append((a, b))

    coords = {}
    for v in neighbors:
        if v in faces:
            incident = {v}
        elif v in corners:
            incident = {
                f for m in neighbors[v] for f in neighbors[m] if f in faces
            }
        else:
            incident = neighbors[v] & faces
        coords[v] = tuple(
            int(a in incident) - int(b in incident) for a, b in axes
        )

    shell = set(product((-1, 0, 1), repeat=3)) - {(0, 0, 0)}
    if set(coords.values()) != shell:
        raise ValueError("Coordinates do not cover the shell exactly")

    # Verify all pairs, including those absent from the supplied relation.
    for a, b in combinations(coords, 2):
        distance = sum(abs(x - y) for x, y in zip(coords[a], coords[b]))
        if (b in neighbors[a]) != (distance == 1):
            raise ValueError("Relation differs from axial adjacency")
    return coords


def main():
    sites = [p for p in product((-1, 0, 1), repeat=3) if any(p)]
    labels = list(range(26))
    Random(41).shuffle(labels)
    label = dict(zip(sites, labels))

    edges = [
        (label[p], label[q]) for p, q in combinations(sites, 2)
        if sum(abs(x - y) for x, y in zip(p, q)) == 1
    ]
    recognize(labels, edges)
    print("Accepted: relabeled shell, 26 elements and 48 edges")

    # Exchange two face-to-midpoint links while preserving every degree.
    a, b = label[(1, 0, 0)], label[(-1, 0, 0)]
    m, n = label[(1, 1, 0)], label[(-1, -1, 0)]
    removed = {frozenset((a, m)), frozenset((b, n))}
    changed = [
        (i, j) for i, j in edges if frozenset((i, j)) not in removed
    ]
    changed.extend([(a, n), (b, m)])

    try:
        recognize(labels, changed)
    except ValueError as error:
        print(f"Rejected: degree-preserving exchange ({error})")
    else:
        raise RuntimeError("Altered relation was accepted")


if __name__ == "__main__":
    main()
