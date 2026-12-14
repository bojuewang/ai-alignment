"""Check an untrusted Smith certificate against a separate group presentation."""

import argparse
import json
from pathlib import Path

LIMIT = 1 << 20
DIM = 32


class BudgetError(ValueError):
    pass


def integer(token):
    if len(token.lstrip("-")) > 1234:
        raise BudgetError("integer too long")
    value = int(token)
    if value.bit_length() > 4096:
        raise BudgetError("integer too large")
    return value


def reject(token):
    raise ValueError("expected integers")


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate field")
    return obj


def decode(raw, fields):
    if len(raw) > LIMIT:
        raise BudgetError("file too large")
    obj = json.loads(raw.decode("utf-8"), parse_int=integer, parse_float=reject,
                     parse_constant=reject, object_pairs_hook=unique)
    require(type(obj) is dict and obj.keys() == set(fields))
    return obj


def require(condition):
    if not condition:
        raise ValueError("invalid data or proof")


def integers(row):
    return type(row) is list and all(type(x) is int for x in row)


def presentation(raw):
    task = decode(raw, ["n", "relators"])
    n, words = task["n"], task["relators"]
    require(type(n) is int and n >= 0 and type(words) is list)
    if max(n, len(words)) > DIM:
        raise BudgetError("dimension limit")
    rows = []
    for word in words:
        require(integers(word))
        row = [0] * n
        for letter in word:
            require(1 <= abs(letter) <= n)
            row[abs(letter) - 1] += 1 if letter > 0 else -1
        rows.append(row)
    return n, rows


def unimodular(matrix):
    """Bareiss elimination; row swaps do not affect absolute determinant."""
    a = [row[:] for row in matrix]
    size = len(a)
    previous = 1
    for k in range(size):
        pivot = next((i for i in range(k, size) if a[i][k]), None)
        if pivot is None:
            return False
        a[k], a[pivot] = a[pivot], a[k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                a[i][j] = (a[k][k]*a[i][j] - a[i][k]*a[k][j]) // previous
        previous = a[k][k]
    return abs(previous) == 1


def product(a, b):
    columns = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in a]


def check(task, raw):
    n, a = task
    m = len(a)
    proof = decode(raw, ["U", "D", "V", "free_rank", "torsion"])
    u, d, v = proof["U"], proof["D"], proof["V"]
    for matrix, rows, cols in [(u, m, m), (d, m, n), (v, n, n)]:
        require(type(matrix) is list and len(matrix) == rows)
        require(all(integers(row) and len(row) == cols for row in matrix))
    require(all(x == 0 for i, row in enumerate(d) for j, x in enumerate(row) if i != j))
    diag = [d[i][i] for i in range(min(m, n))]
    for i, x in enumerate(diag):
        require(x >= 0)
        if i and x:
            require(diag[i-1] and x % diag[i-1] == 0)
    require(type(proof["free_rank"]) is int and proof["free_rank"] == n - sum(map(bool, diag)))
    require(integers(proof["torsion"]) and proof["torsion"] == [x for x in diag if x > 1])
    require(product(product(u, a), v) == d)
    require(unimodular(u) and unimodular(v))


def verdict(task, raw):
    try:
        check(task, raw)
    except BudgetError:
        return "over-budget"
    except (ValueError, RecursionError):
        return "reject"
    return "accept"


def read(path):
    with path.open("rb") as f:
        return f.read(LIMIT + 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", type=Path)
    parser.add_argument("submission", type=Path)
    args = parser.parse_args()
    try:
        result = verdict(presentation(read(args.task)), read(args.submission))
    except BudgetError:
        result = "over-budget"
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    print(result)
    raise SystemExit({"accept": 0, "reject": 1, "over-budget": 3}[result])
