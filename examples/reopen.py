"""Check all 1,024 transitions in a five-bit dependency model."""
from itertools import product


def fresh(state):
    evidence, correction, a, f, independent = state
    shared = evidence and not correction
    return shared, (shared and a, shared and f, independent)


def update(old, new, watch_correction=True, track_q=True):
    _, (p, q, t) = fresh(old)
    changed = [x != y for x, y in zip(old, new)]
    reopened = changed[0] or (watch_correction and changed[1])
    # A caller reopened by a local change reads current evidence directly.
    if reopened or changed[2]:
        p = new[0] and not new[1] and new[2]
    if (track_q and reopened) or changed[3]:
        q = new[0] and not new[1] and new[3]
    if changed[4]:
        t = new[4]
    return p, q, t


if __name__ == "__main__":
    states = list(product([False, True], repeat=5))
    for label, options, expected in [
        ("complete", {}, 0),
        ("missing correction watch", {"watch_correction": False}, 56),
        ("missing Q dependency", {"track_q": False}, 96),
    ]:
        errors = sum(update(a, b, **options) != fresh(b)[1]
                     for a, b in product(states, repeat=2))
        print(label, errors, "mismatches in", len(states)**2)
        assert errors == expected
