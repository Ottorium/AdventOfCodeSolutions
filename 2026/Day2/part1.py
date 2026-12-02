from aocd import get_data, submit

data = get_data(day=2, year=2026)
instructions = [str(s) for s in list(data)]
points = ["r", "o", "y", "g", "b", "v"]

current = "r"
count = 0
for instruction in instructions:
    i = points.index(instruction)
    c = points.index(current)

    if i == c:
        count += 6
    elif i > c:
        count += i - c
        current = instruction

    else:
        count += (6 - c) + i
        current = instruction

print(count)
# submit(ans, day=2, year=2026)
