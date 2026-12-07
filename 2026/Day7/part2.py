import math
from itertools import product

from aocd import get_data, submit

data = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
data = get_data(day=7, year=2026)
lines = data.splitlines()

points = dict()
dependencies_between = dict()
dependencies_offset = dict()
for line in lines:
    left, right = line.split(" is ")
    if right.startswith("at"):
        x, y = right[3:].split(",")
        points[left] = (int(x), int(y))
    elif right.startswith("between"):
        right = right.replace("between ", "")
        l, r = right.split(" and ")
        dependencies_between[left] = dependencies_between.get(left, []) + [(l, r)]
    elif "from" in right:
        l, r = right.split(" from ")
        ox, oy = l.split(",")

        dependencies_offset[left] = dependencies_offset.get(left, []) + [(r, (int(ox), int(oy)))]
    else:
        raise Exception

# if
# a = mid(b, c),
# d = mid(e, f),
# e = b + o,
# f = c + o
# then
# d = a + o
offset_items_with_reversed = list(dependencies_offset.items())
for k, r in list(dependencies_offset.items()):
    for base, o in r:
        offset_items_with_reversed.append((base, [(k, (-o[0], -o[1]))]))
for o1k, o1r in offset_items_with_reversed:
    for o1v in o1r:
        for o2k, o2r in offset_items_with_reversed:
            for o2v in o2r:
                if o1v[1] != o2v[1]: continue
                for b1k, b1r in dependencies_between.items():
                    for b1v in b1r:
                        for b2k, b2r in dependencies_between.items():
                            for b2v in b2r:
                                if o1k not in b2v: continue
                                if o2k not in b2v: continue

                                e2 = o1k
                                a = b1k
                                f2 = o2k
                                d = b2k
                                b2 = o1v[0]
                                o = o1v[1]
                                c2 = o2v[0]

                                for i in range(0, 2):
                                    b = b1v[i]
                                    c = b1v[1 - i]
                                    if b != b2: continue
                                    if c != c2: continue
                                    for j in range(0, 2):
                                        e = b2v[j]
                                        f = b2v[1 - j]
                                        if e != e2: continue
                                        if f != f2: continue
                                        if (a, o) in dependencies_offset.get(d, []): continue

                                        dependencies_offset[d] = dependencies_offset.get(d, []) + [(a, o)]

equalities = []
equations = []

# if a = mid(b, c) and d = mid(b, c) then a = d
for t1, t2 in product(dependencies_between.items(), repeat=2):
    k1, v1 = t1
    k2, v2 = t2
    if t1 == t2: continue
    for a in v1:
        for b in v2:
            if set(a) == set(b):
                equalities.append((k1, k2))

# if a = b + 5 and c = b + 5 then a = c
for t1, t2 in product(dependencies_offset.items(), repeat=2):
    k1, v1 = t1
    k2, v2 = t2
    if t1 == t2: continue
    for a in v1:
        for b in v2:
            if a == b:
                equalities.append((k1, k2))

# if a = b + o and a = c + o then b = c
for k, allt in dependencies_offset.items():
    for t1, t2 in product(allt, repeat=2):
        k1, o1 = t1
        k2, o2 = t2
        if k1 != k2 and o1 == o2:
            equalities.append((k1, k2))

# if z = a + b and z = c + d then a + b = c + d
# if a = b + c and a = b + d then c = d
for new_point, ts in dependencies_between.items():
    for t1, t2 in product(ts, repeat=2):
        if t1 == t2: continue

        common = set(t1).intersection(t2)
        assert len(common) < 2
        t1 = list(t1)
        t2 = list(t2)
        if len(common) == 1:
            c = common.pop()
            t1.remove(c)
            t2.remove(c)

        if len(t1) == 1:
            equalities.append((t1[0], t2[0]))
        else:
            equations.append((t1, t2))


def set_point(k, v):
    equals = []
    for e in equalities:
        if k == e[0]:
            equals.append(e[1])
        elif k == e[1]:
            equals.append(e[0])
    points[k] = v
    for k in equals:
        assert points.get(k, v) == v
        if k in points: continue
        points[k] = v
        set_point(k, v)


for k, v in list(points.items()):
    set_point(k, v)

changed = True
while changed:
    changed = False
    for new_point, allt in dependencies_between.items():
        for t in allt:
            left, right = t
            p1 = points.get(left, "")
            p2 = points.get(right, "")
            c = 0
            if new_point in points: c += 1
            if p1 != "": c += 1
            if p2 != "": c += 1

            if c <= 1: continue
            if c >= 3: continue

            if new_point not in points:
                h = max(p1[0], p2[0])
                l = min(p1[0], p2[0])
                nx = math.floor((h - l) // 2)
                nx = l + nx

                h = max(p1[1], p2[1])
                l = min(p1[1], p2[1])
                ny = math.floor((h - l) // 2)
                ny = l + ny
                set_point(new_point, (nx, ny))
                changed = True
            else:
                middle = points[new_point]

                if p1 == "":
                    other = p2
                    searched = left
                else:
                    other = p1
                    searched = right

                diffx = middle[0] - other[0]
                diffy = middle[1] - other[1]
                nx = middle[0] + diffx
                ny = middle[1] + diffy

                assert searched not in points
                set_point(searched, (nx, ny))
                changed = True

    for new_point, t in dependencies_offset.items():
        for t in t:
            point_without_offset, c = t
            ox, oy = c

            if new_point in points:
                if point_without_offset in points:
                    continue
                else:
                    point_with_offset = points[new_point]
                    nx = point_with_offset[0] - ox
                    ny = point_with_offset[1] - oy
                    set_point(point_without_offset, (nx, ny))
                    changed = True
                    continue
            point_without_offset = points.get(point_without_offset, "")
            if point_without_offset == "":
                continue
            nx = point_without_offset[0] + ox
            ny = point_without_offset[1] + oy
            set_point(new_point, (nx, ny))
            changed = True

    for equ in equations:
        c = 0
        for s in equ:
            for p in list(s):
                if p in points:
                    c += 1
        if c == 3:
            pass
            #print("open", end=" ")
            #print(f"{equ=}")
        if c == 4:
            pass
            #print("solved", end=" ")
            #print(f"{equ=}")

#print(f"{dependencies_between=}")
#print(f"{dependencies_offset=}")
#print(f"{points=}")
#print(f"{equalities=}")
#print(f"{equations=}")
#print("SHOVEL at {},{}".format(points["SHOVEL"][0], points["SHOVEL"][1]))
print("{},{}".format(points["X"][0], points["X"][1]))
# submit(ans, day=7, year=2026)
