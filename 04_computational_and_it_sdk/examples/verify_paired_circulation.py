from itertools import permutations, product


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def trace(u, v):
    origin = (0, 0, 0)
    # Each record holds (position, previous step, incoming step).
    # The record index follows a pulse and never enters the routing rule.
    states = [(origin, None, u), (origin, None, v)]
    history = [tuple(states)]

    for _ in range(6):
        if states[0][0] == states[1][0]:
            outgoing = [neg(states[1][2]), neg(states[0][2])]
        else:
            outgoing = [
                neg(add(previous, incoming))
                for _, previous, incoming in states
            ]

        # Both outgoing steps are determined before either pulse moves.
        states = [
            (add(position, step), incoming, step)
            for (position, _, incoming), step in zip(states, outgoing)
        ]
        history.append(tuple(states))

    return history


def main():
    origin = (0, 0, 0)
    edges = [
        v for v in product((-1, 0, 1), repeat=3)
        if sum(x*x for x in v) == 2
    ]
    count = 0

    for u, v in permutations(edges, 2):
        if sum(a*b for a, b in zip(u, v)) != 1:
            continue

        history = trace(u, v)
        A, B = neg(u), neg(v)
        expected = [(origin, origin), (B, A), (A, B), (origin, origin)]
        positions = [
            tuple(record[0] for record in pair) for pair in history
        ]

        require(positions == expected + expected[1:],
                f"Route mismatch: {u}, {v}")
        require(history[3] == history[6],
                f"Memory mismatch: {u}, {v}")
        require(history == [pair[::-1] for pair in trace(v, u)],
                f"Input order affected routing: {u}, {v}")
        count += 1

    require(count == 48, f"Unexpected pair count: {count}")
    print(f"Ordered collision preparations verified: {count}")
    print("Both directed pulse states recur from transfer 3 to transfer 6.")


if __name__ == "__main__":
    main()
