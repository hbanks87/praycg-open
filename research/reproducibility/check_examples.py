"""Small, synthetic checks for PRAYCG timing examples. Run with Python 3.11+."""
from itertools import accumulate, product


def stored(samples, historical):
    """Use integer ticks to isolate omission, without floating point rounding."""
    fields = [samples[0]]
    predicted = samples[0] + 1
    for t in samples[1:]:
        omitted = t == predicted
        fields.append(None if omitted else t)
        predicted = t + (2 if historical and omitted else 1)
    return tuple(fields)


def histories(historical):
    out = {}
    for increments in product((1, 2), repeat=11):
        times = tuple(accumulate(increments, initial=0))
        fields = stored(times, historical)
        if fields[-1] is not None:
            assert fields not in out
            out[fields] = times
    return out


def ambiguity():
    assert stored((0, 1, 3, 4), True) == stored((0, 1, 2, 4), False) == (0, None, None, 4)
    old, fixed = histories(True), histories(False)
    overlap = old.keys() & fixed.keys()
    assert len(old) == len(fixed) == 1024 and len(overlap) == 41
    diffs = [{i for i in range(12) if old[k][i] != fixed[k][i]} for k in overlap]
    checks = [
        ({0, 11}, (0, 0)),
        ({0, 4, 8, 11}, (11, 12)),
        ({0, 3, 7, 11}, (15, 17)),
        ({0, 3, 4, 7, 8, 11}, (23, 29)),
        (set(range(0, 12, 2)) | {11}, (33, 47)),
        (set(range(12)), (40, 81)),
    ]
    for rows, expected in checks:
        hits = [len(d & rows) for d in diffs]
        result = sum(bool(x) for x in hits), sum(hits)
        print(sorted(rows), 'distinguished pairs and differences at observed rows', result)
        assert result == expected


def examples():
    def nearest(times):
        return min(range(len(times)), key=lambda i: abs(times[i] - 15))

    assert (1, nearest([0, 6, 12, 22]), nearest([0, 5, 10, 15])) == (1, 2, 3)
    left, right = set(range(5)), set(range(4, 9))
    assert (len(left & right), len(left - right), len(right - left), 44 - len(left | right)) == (1, 4, 4, 35)
    before, after = 2, -3
    assert after < before and abs(after) > abs(before)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization so the checks execute.")
    ambiguity()
    examples()
    print("Synthetic timestamp, row selection and membership examples passed.")
