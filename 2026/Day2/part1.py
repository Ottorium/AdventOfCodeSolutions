from aocd import get_data, submit

data = get_data(day=2, year=2026)
#data = """obbvb"""
instructions = [str(s) for s in list(data)]
points = ["r", "o", "y", "g", "b", "v"]

current = "r"
count = 0
for instruction in instructions:
    i =  points.index(instruction)
    c = points.index(current)

    if i == c:
        count += 6
        print("e")
        print(6, count, current)
        continue

    if i > c:
        count += i - c
        current = instruction
        print("h")
        print(i - c, count, current)
    else:
        count += (6-c)+i
        current = instruction
        print("l")
        print(6-i+c, count, current)

    print()

print(count)
# submit(ans, day=2, year=2026)
