from copy import deepcopy
from itertools import product

from aocd import get_data, submit
import sys

sys.setrecursionlimit(10000)

data = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
data = get_data(day=9, year=2026)
lines = data.splitlines()
grid = [list(x) for x in lines]
number_of_path_points = sum([1 if x != "#" else 0 for y in grid for x in y])


def get_trys(current):
    xx, yy = current
    above = 0
    below = 0
    left = 0
    right = 0

    if yy - 1 == -1 or grid[yy - 1][xx] in ["-", "L", "J", "#"]:
        above = -1
    elif grid[yy - 1][xx] in ["|", "F", "7"]:
        above = 1

    if yy + 1 == len(grid) or grid[yy + 1][xx] in ["-", "F", "7", "#"]:
        below = -1
    elif grid[yy + 1][xx] in ["|", "L", "J"]:
        below = 1

    if xx - 1 == -1 or grid[yy][xx - 1] in ["|", "7", "J", "#"]:
        left = -1
    elif grid[yy][xx - 1] in ["-", "F", "L"]:
        left = 1

    if xx + 1 == len(grid[yy]) or grid[yy][xx + 1] in ["|", "F", "L", "#"]:
        right = -1
    elif grid[yy][xx + 1] in ["-", "7", "J"]:
        right = 1

    trys = ["|", "-", "7", "J", "F", "L"]
    if above == -1:
        for xx in ["|", "L", "J"]:
            if xx not in trys: continue
            trys.remove(xx)
    if below == -1:
        for xx in ["|", "F", "7"]:
            if xx not in trys: continue
            trys.remove(xx)
    if left == -1:
        for xx in ["-", "7", "J"]:
            if xx not in trys: continue
            trys.remove(xx)
    if right == -1:
        for xx in ["-", "F", "L"]:
            if xx not in trys: continue
            trys.remove(xx)

    if above == 1:
        for xx in ["-", "F", "7"]:
            if xx not in trys: continue
            trys.remove(xx)
    if below == 1:
        for xx in ["-", "J", "L"]:
            if xx not in trys: continue
            trys.remove(xx)
    if left == 1:
        for xx in ["|", "F", "L"]:
            if xx not in trys: continue
            trys.remove(xx)
    if right == 1:
        for xx in ["|", "7", "J"]:
            if xx not in trys: continue
            trys.remove(xx)

    return trys


def pprint(grid):
    for i in range(len(grid)):
        for x in grid[i]:
            print(f"{x}", end="")
        print()
    print()


def floodfill(x, y, seen):
    new_found = list()
    c = 0
    q = {(x, y)}
    while q:
        cx, cy = q.pop()
        c += 1
        seen.add((cx, cy))
        new_found.append((cx, cy))
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = cx + dx, cy + dy
            if (nx, ny) in seen: continue
            if nx < 0 or nx >= len(grid) or ny < 0 or ny >= len(grid[0]): continue
            if grid[ny][nx] != ".": continue
            q.add((nx, ny))

    return c, new_found, seen


def apply_changes(changes, undo=False):
    for xx, yy, c in changes:
        grid[yy][xx] = c
        if undo:
            grid[yy][xx] = "."


changed = True
while changed:
    changed = False
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            c = grid[y][x]
            if c != ".": continue

            tries = get_trys((x, y))
            if len(tries) != 1: continue

            grid[y][x] = tries[0]
            changed = True

right = (1, 0)
left = (-1, 0)
above = (0, -1)
below = (0, 1)
char_dirs = {
    "|": (below, above),
    "-": (left, right),
    "F": (below, right),
    "7": (below, left),
    "J": (above, left),
    "L": (above, right),
}


def check_loop(startpoint):
    cx, cy = startpoint
    sx, sy = startpoint
    coming_from = char_dirs[grid[cy][cx]][0]
    visited = 0
    px, py = cx + coming_from[0], cy + coming_from[1]
    while True:
        if grid[cy][cx] == ".":
            return "open"

        visited += 1
        c = grid[cy][cx]
        dirs = char_dirs[c]
        xx, yy = cx + dirs[0][0], cy + dirs[0][1]
        if xx == px and yy == py:
            nx, ny = cx + dirs[1][0], cy + dirs[1][1]
        else:
            nx, ny = cx + dirs[0][0], cy + dirs[0][1]

        if nx == sx and ny == sy:
            if visited == number_of_path_points:
                return "FULL_SUCCESS"
            else:
                return "small_loop"

        px, py = cx, cy
        cx, cy = nx, ny


solutions = set()


def fill(to_fill, changes):
    global solutions
    if len(to_fill) == 0:
        solutions.add(frozenset(deepcopy(changes)))
        return

    x, y = to_fill[-1]
    to_fill = to_fill[:-1]

    assert grid[y][x] == "."

    trs = get_trys((x, y))
    for t in trs:
        grid[y][x] = t
        changes.append((x, y, t))
        fill(to_fill, changes)
        grid[y][x] = "."
        changes.remove((x, y, t))
    to_fill.append((x, y))
    return


seen = set()
lakes = []
for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == ".":
            if (x, y) in seen: continue
            patch_size, new, seen = floodfill(x, y, seen)
            lakes.append((new, patch_size))

lakes.sort(key=lambda t: t[1])
lake_solutions = dict()
for t, p in lakes:
    solutions = set()
    fill(t, list())
    if not solutions:
        pass
    lake_solutions[frozenset(t)] = frozenset(solutions)
found = False
for l in lake_solutions.keys():
    for solution in deepcopy(lake_solutions[l]):
        apply_changes(solution)
        ls = set(l)
        while True:
            if len(ls) == 0:
                break

            r = check_loop(ls.pop())
            if r == "FULL_SUCCESS":
                found = True
                break
            elif r == "small_loop":
                n = set(lake_solutions[l])
                n.remove(solution)
                lake_solutions[l] = frozenset(n)
                break
        apply_changes(solution, undo=True)
    if found: continue

solutions2d = [list(x) for x in lake_solutions.values()]

for c in product(*solutions2d):
    for s in c:
        apply_changes(s)
    r = check_loop((0, 0))
    if r == "FULL_SUCCESS":
        break
    for s in c:
        apply_changes(s, undo=True)

ans = 0
for y in range(len(grid)):
    for x in range(len(grid[y])):
        c = grid[y][x]
        bpt = 0
        if c == "|":
            bpt = 2
        elif c == "-":
            bpt = 3
        elif c == "F":
            bpt = 5
        elif c == "7":
            bpt = 7
        elif c == "L":
            bpt = 11
        elif c == "J":
            bpt = 13
        ans += bpt * (1 + y + x * 1000)
print(ans)
