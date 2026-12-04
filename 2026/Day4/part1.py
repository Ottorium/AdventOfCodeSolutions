from aocd import get_data
from itertools import *

data = get_data(day=4, year=2026)

lines = data.splitlines()
all_instructions = list("roygbv")

ans = 0


def gets_printed_correctrly(barcode, instructions):
    if not instructions:
        return False
    printed = "".join(instructions) * 10


    for i in range(0, len(barcode)):
        if barcode[i] == "?":
            continue

        if printed[i] != barcode[i]:
            return False
    return True


for line in lines:
    found = False
    for l in range(0, len(line) + 1):
        if not found:
            for instructions in product(all_instructions, repeat=l):
                if gets_printed_correctrly(line, list(instructions)):
                    ans += l
                    found = True
                    break
print(ans)
# submit(ans, day=4, year=2026)
