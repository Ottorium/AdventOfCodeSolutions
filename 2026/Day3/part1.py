from aocd import get_data, submit

data = get_data(day=3, year=2026)

grid = [list(x) for x in [c for c in data.splitlines()]]


def countSquares(grid, i, j):
    horizontal = []
    for j2 in range(j + 1, len(grid[i])):
        if grid[i][j2] == "#":
            horizontal.append(j2 - j)

    vertical = []
    for i2 in range(i + 1, len(grid)):
        if grid[i2][j] == "#":
            vertical.append(i2 - i)

    common = list(set(vertical).intersection(horizontal))

    squares = []
    for c in common:
        if grid[i + c][j + c] == "#":
            squares.append((i, j))

    return len(squares)


s = 0
for i in range(len(grid)):
    for j in range(len(grid)):
        if grid[i][j] == '#':
            s += (countSquares(grid, i, j))

print(s)
# submit(ans, day=3, year=2026)
