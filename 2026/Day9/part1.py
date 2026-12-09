import curses
from locale import currency

from aocd import get_data, submit
from sympy.tensor.tensor import tensor_indices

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

        if bpt == 0: continue

        pos_factor = 1
        pos_factor += y
        pos_factor += x * 1000

        ans += bpt * pos_factor

print(ans)
# submit(ans, day=9, year=2026)
