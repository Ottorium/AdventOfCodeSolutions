from aocd import get_data, submit

data = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
data = get_data(day=11, year=2026)

acc = 2026
for line in data.splitlines():
    instr = line.strip().split("= ")[1]
    if "if" in instr:
        only_if = instr.split(" if ")[1]
        instr = instr.split(" if ")[0]
        if " < " in only_if:
            if acc >= int(only_if.split(" < ")[1]):
                continue
            instr = instr.split(" <")[0]
        else:
            if acc <= int(only_if.split(" > ")[1]):
                continue
            instr = instr.split(" >")[0]

    if "+" in instr:
        acc = acc + int(instr.split(" + ")[1])
    else:
        acc = int(instr.split(" - ")[0]) - acc
print(acc)
# submit(ans, day=11, year=2026)
