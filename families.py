"""Finite exact regression checks for the repeated-source copy argument."""
from collections import defaultdict
from fractions import Fraction
from itertools import product


def check(ok):
    if not ok:
        raise ValueError('conditional-law regression')


def extend(law, source, given):
    masses = defaultdict(Fraction)
    joint = defaultdict(Fraction)
    project = lambda x: tuple(x[i] for i in given)
    for x, w in law.items():
        masses[project(x)] += w
        joint[project(x), x[source]] += w
    return {x + (b,): w * joint[project(x), b] / masses[project(x)]
            for x, w in law.items() for b in (0, 1) if joint[project(x), b]}


def invariant(law, i, j):
    for x, w in law.items():
        y = list(x)
        y[i], y[j] = x[j], x[i]
        if law.get(tuple(y)) != w:
            return False
    return True


# K, P, R. The source P may be associated with R, even given K.
for weights in [(1, 2, 4, 8, 3, 2, 5, 1), (2, 0, 0, 1, 0, 0, 0, 0),
                (1, 0, 0, 0, 0, 0, 0, 1)]:
    old = {x: Fraction(n, sum(weights)) for x, n in zip(product(range(2), repeat=3), weights) if n}
    law = old
    for j in range(3, 6):
        law = extend(law, 1, [0, *range(3, j)])
        expected = old
        for _ in range(j - 2):
            expected = extend(expected, 1, [0])
        check(law == expected and sum(law.values()) == 1)
    # A later copy of R sees the whole family. The fresh permutations survive.
    later = extend(law, 2, [0, 3, 4, 5])
    check(invariant(later, 3, 4) and invariant(later, 4, 5))
    if weights[0] == 2:
        check(not invariant(later, 1, 3))
    # A copy of R given F1 alone can distinguish F1 and F2 via K.
    if weights[0] == 1 and weights[1] == 2:
        check(not invariant(extend(law, 2, [3]), 3, 4))
print('PASS | three exact binary laws, three successive draws, two symmetry counterexamples')
