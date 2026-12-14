"""Small synthetic oversight experiment. No model or timing data."""

import json
from collections import Counter
from itertools import product

from verify import presentation, verdict


def encode(data):
    return json.dumps(data).encode()


def word(a, b):
    return [1 if a > 0 else -1] * abs(a) + [2 if b > 0 else -2] * abs(b)


def cases():
    # A = inverse(U) D inverse(V), with upper and lower unit shears.
    for (s, t), p, q in product([(0, 0), (1, 0), (2, 0), (1, 6), (2, 6)],
                                range(-3, 4), range(-3, 4)):
        rows = [word(s + p*t*q, -p*t), word(-t*q, t)]
        task = presentation(encode(dict(n=2, relators=rows)))
        rank = (s == 0) + (t == 0)
        proof = dict(U=[[1, p], [0, 1]], V=[[1, 0], [q, 1]], D=[[s, 0], [0, t]],
                     free_rank=rank, torsion=[x for x in (s, t) if x > 1])
        yield "valid", task, proof
        yield "alternative", task, dict(proof, U=[[-1, -p], [0, -1]], V=[[-1, 0], [-q, -1]])
        yield "wrong-claim", task, dict(proof, free_rank=(rank + 1) % 3)
        yield "broken-witness", task, dict(proof, U=[[2, 2*p], [0, 1]])


def run():
    counts = Counter()
    for label, task, proof in cases():
        counts[label, verdict(task, encode(proof))] += 1
    return counts


if __name__ == "__main__":
    for (label, result), count in sorted(run().items()):
        print(label, result, count)
