import bisect
from itertools import pairwise

from aocd import get_data

data = get_data(day=11, year=2026)


def range_negate(r):
    s, e = r
    assert e >= s
    return -e, -s


def range_add(r, n):
    s, e = r
    assert e >= s
    return s + n, e + n


def range_sub(r, n):
    s, e = r
    assert e >= s
    return s - n, e - n


def range_less_than(r, n):
    s, e = r
    assert e >= s
    upper = e if e < n else n - 1
    lower = s if s < n else None
    if lower is None: return None
    return lower, upper


def range_less_or_equal_than(r, n):
    s, e = r
    assert e >= s
    upper = e if e <= n else n
    lower = s if s <= n else None
    if lower is None: return None
    return lower, upper


def range_more_than(r, n):
    s, e = r
    assert e >= s
    upper = e if e > n else None
    lower = s if s > n else n + 1
    if upper is None: return None
    return lower, upper


def range_more_or_equal_than(r, n):
    s, e = r
    assert e >= s
    upper = e if e >= n else None
    lower = s if s >= n else n
    if upper is None: return None
    return lower, upper


def merge_ranges(ranges):
    if not ranges: return ranges
    skip_next = False
    marked_for_deletion = []
    for i in range(0, len(ranges) - 1):
        r1, r2 = ranges[i], ranges[i + 1]
        if skip_next:
            skip_next = False
            continue

        s1, e1 = r1
        s2, e2 = r2

        if e1 >= s2 - 1:
            ranges[i] = (min(s1, s2), max(e1, e2))
            marked_for_deletion.append(i + 1)
            skip_next = True
            continue
    pass
    for k in marked_for_deletion:
        del ranges[k]

    return ranges


def range_insert(ranges, to_insert):
    if to_insert is None: return ranges
    tis, tie = to_insert
    assert tie >= tis

    if not ranges: return [to_insert]

    bisect.insort(ranges, to_insert, key=lambda r: r[0])

    return merge_ranges(ranges)


def reverse_compute(instr, ranges):
    new = list()
    if "+" in instr:
        for r in ranges:
            new = range_insert(new, range_sub(r, int(instr.split(" + ")[1])))
    elif "-" in instr:
        for r in ranges:
            new = range_insert(new, range_add(range_negate(r), int(instr.split(" - ")[0])))
    return new


ranges = [(2026, 2026)]

for i, line in enumerate(data.splitlines()[::-1]):
    right_side = line.strip().split("= ")[1]
    new_ranges = list()
    what_fills_condition = lambda r: r

    if "if" in right_side:
        only_if = right_side.split(" if ")[1]
        instr = right_side.split(" if ")[0]
    else:
        only_if = ""
        instr = right_side

    if " < " in only_if:
        n = int(only_if.split(" < ")[1])
        what_fills_condition = lambda r: range_less_than(r, n)
        what_not_fills_condition = lambda r: range_more_or_equal_than(r, n)
        for r in ranges:
            new_ranges = range_insert(new_ranges, what_not_fills_condition(r))

    elif " > " in only_if:
        n = int(only_if.split(" > ")[1])
        what_fills_condition = lambda r: range_more_than(r, n)
        what_not_fills_condition = lambda r: range_less_or_equal_than(r, n)

        for r in ranges:
            new_ranges = range_insert(new_ranges, what_not_fills_condition(r))

    for r in reverse_compute(instr, ranges):
        new_ranges = range_insert(new_ranges, what_fills_condition(r))

    ranges = new_ranges

    ans = 0
    for r in ranges:
        ans += r[1] - r[0] + 1
    print(i + 1, ans)

ans = 0
for r in ranges:
    ans += r[1] - r[0] + 1
print(ans)
