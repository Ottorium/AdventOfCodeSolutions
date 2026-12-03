from aocd import get_data, submit

data = get_data(day=3, year=2026)

grid = [list(x) for x in [c for c in data.splitlines()]]


def countSquares(grid, i, j):
    offsets = []
    for i2 in range(i, len(grid)):
        for j2 in range(j + 1, len(grid[i2])):
            if grid[i2][j2] == "#":
                offsets.append((i2 - i, j2 - j))
    print(offsets)

    ly = len(grid)
    lx = len(grid[0])
    squares = []
    for offset in offsets:
        r1y = i + offset[1] + offset[0]
        r1x = j - offset[0] + offset[1]
        r2y = i + offset[1]
        r2x = j - offset[0]

        print(f"n for {offset}:", end=" ")
        print((r1y, r1x), (r2y, r2x))

        if r1y < 0 or r2y < 0 or r1x < 0 or r2x < 0 or r1y >= ly or r2y >= lx or r1x >= lx or r2x >= lx:
            continue

        if grid[r1y][r1x] == "#" and grid[r2y][r2x] == "#":
            squares.append((i, j, offset))

    print(squares)
    return squares


for i in range(len(grid)):
    print(grid[i])

s = []
for i in range(len(grid)):
    for j in range(len(grid)):
        if grid[i][j] == '#':
            print(i, j)
            s += countSquares(grid, i, j)

print(s)
print(len(s))
# submit(ans, day=3, year=2026)
