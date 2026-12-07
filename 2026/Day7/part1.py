import math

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
        r, l = right.split(" and ")
        dependencies_between[left] = (r, l)
    elif "from" in right:
        l, r = right.split(" from ")
        ox, oy = l.split(",")
        dependencies_offset[left] = (r, (int(ox), int(oy)))
    else:
        raise Exception



changed = True
while changed:
    changed = False
    for new_point, t in dependencies_between.items():
        if new_point in points:
            continue
        left, right = t
        p1 = points.get(left, "")
        p2 = points.get(right, "")
        if p1 == "" or p2 == "":
            continue

        h = max(p1[0], p2[0])
        l = min(p1[0], p2[0])
        nx = math.floor((h - l) // 2)
        nx = l + nx

        h = max(p1[1], p2[1])
        l = min(p1[1], p2[1])
        ny = math.floor((h - l) // 2)
        ny = l + ny


        points[new_point] = (nx, ny)
        changed = True
    for new_point, t in dependencies_offset.items():
        if new_point in points:
            continue
        old_p, c = t
        ox, oy = c
        old_p = points.get(old_p, "")
        if old_p == "":
            continue
        nx = old_p[0] + ox
        ny = old_p[1] + oy
        points[new_point] = (nx, ny)
        changed = True

print(f"{points["SHOVEL"][0]},{points["SHOVEL"][1]}")
# submit(ans, day=7, year=2026)
