"""Testgen demonstration for the existing in-memory dispatcher, retrospective."""
from collections import Counter
from itertools import permutations, product
from delivery import dispatch


def inventory():
    # Parent promise: each waiter's actual continuation consumes the computed
    # value exactly once. Independent callers can be visited in either order.
    for order, stages, revision, value in product(
        permutations("PQ"), product("AF", repeat=2), (6, 7), ("yes", "no")
    ):
        eligible = dict(P=("P", stages[0], 1), Q=("Q", stages[1], 2))
        waiters = [eligible[k] for k in order]
        expected = Counter([(("P", stages[0], 1, revision), value),
                            (("Q", stages[1], 2, revision), value)])
        yield ("".join(order), "".join(stages), revision, value), waiters, expected


def observe(waiters, revision, value, fault):
    starts, effects = [], []

    def compute():
        starts.append(value)
        return value

    def consume(address, returned):
        if fault == "constant":
            returned = "yes"
        if fault == "wrong-stage":
            address = (address[0], "A", *address[2:])
        if fault == "duplicate" and effects:
            address = effects[0][0]
        if fault == "stale":
            address = (*address[:3], revision - 1)
        effects.append((address, returned))

    dispatch(waiters, revision, compute, consume)
    return starts, Counter(effects)


def examine(rows, fault=""):
    # Enumerate the required addresses separately from the candidate results.
    remaining = set(product(("PQ", "QP"), ("AA", "AF", "FA", "FF"),
                            (6, 7), ("yes", "no")))
    failures = []
    for key, waiters, expected in rows:
        if key not in remaining:
            raise ValueError("duplicate or extra case", key)
        remaining.remove(key)
        starts, observed = observe(waiters, key[2], key[3], fault)
        if starts != [key[3]] or observed != expected:
            failures.append((key, expected, observed))
    if remaining:
        raise ValueError("missing cases", sorted(remaining))
    return failures


if __name__ == "__main__":
    rows = list(inventory())
    for fault, count in [("", 0), ("constant", 16), ("wrong-stage", 24),
                         ("duplicate", 32), ("stale", 32)]:
        failures = examine(rows, fault)
        print(fault or "original", len(failures), "mismatches in", len(rows))
        if len(failures) != count:
            raise AssertionError((fault, failures[:1]))
    for altered, reason in [(rows[:-1], "missing cases"),
                            (rows[:-1] + rows[:1], "duplicate or extra case")]:
        try:
            examine(altered)
        except ValueError as err:
            if err.args[0] != reason:
                raise
            print("rejected", err)
        else:
            raise AssertionError("inventory defect survived")
