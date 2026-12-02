from aocd import get_data, submit

data = get_data(day=2, year=2026)
instructions = [str(s) for s in list(data)]
points = ["r", "o", "y", "g", "b", "v"]

current = "r"
count = 0
rs = instructions.count("r")
os = instructions.count("o")
ys = instructions.count("y")
gs = instructions.count("g")
bs = instructions.count("b")
vs = instructions.count("v")
instructions = os*"o"+ys* "y"+gs* "g"+bs* "b"+vs* "v" + "r" * rs
instructions = list(reversed(instructions))

print(instructions)

for instruction in instructions:
    i =  points.index(instruction)
    c = points.index(current)

    if i == c:
        count += 6

        continue

    if i > c:
        count += i - c
        current = instruction

    else:
        count += (6-c)+i
        current = instruction


    print()

print(count)
# submit(ans, day=2, year=2026)
