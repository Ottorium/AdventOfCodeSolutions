from aocd import get_data, submit
import math
import sys

sys.setrecursionlimit(10000)

data = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
data = get_data(day=6, year=2026)
lines = data.splitlines()

cons = {}
ids = set()
ans = 0
for line in lines:
    l, rss = line.split("-")
    rs = rss.split(",")
    ids.add(int(l))
    for r in rs:
        ids.add(int(r))
        cons[int(l)] = cons.get(int(l), []) + [int(r)]
        cons[int(r)] = cons.get(int(r), []) + [int(l)]

edges = dict()
for k, v in cons.items():
    if len(v) < 4:
        edges[k] = v

grid = []
s = math.floor(math.sqrt(len(ids)))
grid = [[]] * s
for i in range(len(grid)):
    grid[i] = [0] * s


def get_neighbors(grid, r, c):
    neigs = []
    for d in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr = r + d[0]
        nc = c + d[1]
        if nr < 0 or nc < 0 or nr >= len(grid) or nc >= len(grid):
            continue
        neigs.append(grid[nr][nc])
    return neigs


def solve(grid, connections, ids_left):
    er = -1
    ec = -1
    for r in range(len(grid)):
        for c in range(len(grid)):
            if grid[r][c] == 0:
                er = r
                ec = c
                break
        if er != -1:
            break
    if er == -1:
        return grid

    if er > 0:
        n = grid[er - 1][ec]
        left_r = connections[n].copy()

        for x in get_neighbors(grid, er - 1, ec):
            if x != 0:
                left_r.remove(x)
    else:
        left_r = edges
    if ec > 0:
        n = grid[er][ec - 1]
        left_c = connections[n].copy()
        for x in get_neighbors(grid, er, ec - 1):
            if x != 0:
                left_c.remove(x)
    else:
        left_c = edges
    common = set(left_r).intersection(set(left_c))
    for id in common:
        if id not in ids_left:
            continue
        grid[er][ec] = id
        ids_left.remove(id)
        s = solve(grid, connections, ids_left)
        ids_left.add(id)
        if s is not None:
            return s
        grid[er][ec] = 0

    return None


def rot_90(l):
    return list(zip(*l[::-1]))


def get_coords(g, id):
    for r in range(len(g)):
        for c in range(len(g)):
            if g[r][c] == id:
                return f"{c},{r}"
    return "not found"


ids = set(sorted(ids))
grid = solve(grid, cons, ids)

rots = [grid, rot_90(grid), rot_90(rot_90(grid)), rot_90(rot_90(rot_90(grid)))]
found = False


# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
def check_coords(g, ox, oy):
    n1 = get_coords(g, 1)
    n2 = get_coords(g, 2)
    n3 = get_coords(g, 3)

    return n1 == f"{30 - ox},{47 - oy}" and n2 == f"{59 - ox},{29 - oy}" and n3 == f"{35 - ox},{56 - oy}"


offset = ()
for g in rots:
    for ox in range(0, 50):
        for oy in range(0, 50):
            if check_coords(g, ox, oy):
                grid = g
                offset = (ox, oy)
                found = True
                break
        if found: break
    if found: break

coords = list(reversed(get_coords(grid, 2026).split(",")))
print(f"{int(coords[0]) + offset[1]},{int(coords[1]) + offset[0]}")

# submit(ans, day=6, year=2026)
