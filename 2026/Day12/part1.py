import heapq
from functools import lru_cache

from aocd import get_data

data = get_data(day=12, year=2026)
blocks = data.split("\n\n\n")
ROOMS = {
    block[6]: (
        [list(x) for x in block.split("\n\n")[1].splitlines()],
        [list(x) for x in block.split("\n\n")[2].splitlines()],
    ) for block in blocks
}
WIDTH = len(ROOMS["T"][1])
MIDDLE = WIDTH // 2
CELLS = [(x, y) for x in range(WIDTH) for y in range(WIDTH)]
EDGES = [(x, y) for x, y in CELLS if x == 0 or y == 0 or x == WIDTH - 1 or y == WIDTH - 1]

position_map = {
    "TOP": (MIDDLE, 0),
    "BOTTOM": (MIDDLE, WIDTH - 1),
    "LEFT": (0, MIDDLE),
    "RIGHT": (WIDTH - 1, MIDDLE),
}
inverse_position = lambda d: {"TOP": "BOTTOM", "BOTTOM": "TOP", "LEFT": "RIGHT", "RIGHT": "LEFT"}[d]


def print_costs(costs):
    for k, v in costs.items():
        print(k)
        for k, v in v.items():
            print(f"\t{k}: {v}")


def get_costs(named_start, named_goals, walkable):
    sname, start = named_start
    seen = set()
    q = [(0, start[0], start[1])]
    solutions = {}
    while q:
        c, cx, cy = heapq.heappop(q)
        seen.add((cx, cy))

        if (cx, cy) in [p for _, p in named_goals]:
            name = [n for n, p in named_goals if p == (cx, cy)][0]
            if solutions.get((start, (name, cx, cy)), None) is None:
                solutions[(sname, name)] = c

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = cx + dx, cy + dy
            if (nx, ny) not in walkable: continue
            if (nx, ny) in seen: continue
            heapq.heappush(q, (c + 1, nx, ny))

    return solutions


mundane_costs = dict()
for k, r in ROOMS.items():
    assert len(r[1]) == len(r[1][0])
    goals = [(x, y) for x, y in EDGES if r[1][y][x] == "."]
    walkable = [(x, y) for x, y in CELLS if r[1][y][x] == "."]

    named_goals = []
    for g in goals:
        name = None
        if g[0] == MIDDLE and g[1] == WIDTH - 1:
            name = "BOTTOM"
        elif g[0] == MIDDLE and g[1] == 0:
            name = "TOP"
        elif g[0] == 0 and g[1] == MIDDLE:
            name = "LEFT"
        elif g[0] == WIDTH - 1 and g[1] == MIDDLE:
            name = "RIGHT"
        else:
            raise Exception
        named_goals.append((name, g))
    for start in named_goals:
        mundane_costs[k] = mundane_costs.get(k, dict()) | (get_costs(start, named_goals, walkable))


@lru_cache
def find_recursive_costs(depth):
    if depth == 0: return mundane_costs

    costs = dict()
    for room_name in ROOMS.keys():
        room_costs = dict()
        for start in ["TOP", "BOTTOM", "LEFT", "RIGHT"]:
            for goal in ["TOP", "BOTTOM", "LEFT", "RIGHT"]:

                cost = find_shortest_path(room_name, depth, start, goal)
                if cost is not None:
                    room_costs[(start, goal)] = cost
        costs[room_name] = room_costs
    return costs


@lru_cache
def find_shortest_path(room, depth, start_name, goal_name):
    start, goal = position_map[start_name], position_map[goal_name]
    grid = ROOMS[room][0]
    seen = set()
    costs = find_recursive_costs(depth - 1)
    q = [(0, start, start_name)]
    best = None
    while q:
        cost, (cx, cy), from_name = heapq.heappop(q)
        seen.add((cx, cy, from_name))

        room_name = grid[cy][cx]
        room_costs = costs[room_name]
        if (cx, cy) == goal and room_costs.get((from_name, goal_name), None) is not None:
            here = cost + room_costs[(from_name, goal_name)]
            best = here if best is None else min(here, best) if here is not None else None

        for dx, dy, to_name in [(-1, 0, "LEFT"), (1, 0, "RIGHT"), (0, -1, "TOP"), (0, 1, "BOTTOM")]:
            nx, ny = cx + dx, cy + dy
            if (nx, ny) not in CELLS: continue
            if (nx, ny, inverse_position(to_name)) in seen: continue
            if room_costs.get((from_name, to_name), None) is None: continue

            calculated_cost = cost + room_costs[(from_name, to_name)] + 1

            next = (calculated_cost, (nx, ny), inverse_position(to_name))
            heapq.heappush(q, next)
    return best


# print_costs(mundane_costs)
# print("\n\n")
rec_costs = find_recursive_costs(9)
cost = rec_costs["T"]
# print_costs(rec_costs)
print(f"cost: {cost[('LEFT', 'RIGHT')]}")
