import heapq
from collections import deque

from aocd import get_data, submit


def dijkstra(start, goals, walkable):
    seen = set()
    q = [(0, start[0], start[1])]
    while q:
        c, cx, cy = heapq.heappop(q)
        seen.add((cx, cy))

        if (cx, cy) in goals:
            return c

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = cx + dx, cy + dy
            if (nx, ny) not in walkable: continue
            if (nx, ny) in seen: continue
            heapq.heappush(q, (c + 1, nx, ny))

    return seen


ans = 1
for grid in [[list(line) for line in block.split("\n")] for block in get_data(day=10, year=2026).split("\n\n")]:
    cells = [(x, y) for y in range(len(grid)) for x in range(len(grid[0]))]
    dots = [(x, y) for x, y in cells if grid[y][x] == "."]
    robots = [(x, y) for x, y in cells if grid[y][x] == "@"]
    shelters = [(x, y) for x, y in cells if grid[y][x] == "S"]
    walkable = dots + robots + shelters

    paths = [dijkstra(r, shelters, walkable) for r in robots]
    print(paths)
    ans *= sum(paths)

print(ans)
