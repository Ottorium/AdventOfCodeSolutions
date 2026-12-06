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


ids = set(sorted(ids))
grid = solve(grid, cons, ids)
ans = grid[int((s - 1) / 2)][int((s - 1) / 2)]
print(ans)
# submit(ans, day=6, year=2026)
