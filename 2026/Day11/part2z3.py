from aocd import get_data, submit
import z3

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
#data = get_data(day=11, year=2026)


s = z3.Solver()
acc_0 = z3.Int(f"acc_{0}")
acc_previous = acc_0
for i, line in enumerate(data.splitlines()):
    acc_i = z3.Int(f"acc_{i + 1}")
    #s.add(acc_i >= 0)

    instr = line.strip().split("= ")[1]

    condition = True
    if "if" in instr:
        only_if = instr.split(" if ")[1]
        instr = instr.split(" if ")[0]
        if " < " in only_if:
            condition = acc_previous < int(only_if.split(" < ")[1])

            instr = instr.split(" <")[0]
        else:
            condition = acc_previous > int(only_if.split(" > ")[1])
            instr = instr.split(" >")[0]

    if "+" in instr:
        n = int(instr.split(" + ")[1])
        s.add(z3.If(condition, acc_i == acc_previous + n, acc_i == acc_previous))
    else:
        n = int(instr.split(" - ")[0])
        s.add(z3.If(condition, acc_i == n - acc_previous, acc_i == acc_previous))
    acc_previous = acc_i
s.add(acc_previous == 2026)

res = s.check()
solves = set()
while res == z3.sat:
    m = s.model()
    v = m.eval(acc_0)
    solves.add(v)
    #print(v, c)
    s.add(acc_0 != v)
    res = s.check()
solves = [int(str(solve)) for solve in solves]
solves.sort()
print(len(solves), solves)
print()


# submit(ans, day=11, year=2026)
