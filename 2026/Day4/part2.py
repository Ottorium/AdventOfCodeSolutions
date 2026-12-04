from aocd import get_data

data = get_data(day=4, year=2026)

lines = data.splitlines()

ans = 0


def is_possible(l, line):
    parts = [line[i:i + l] for i in range(0, len(line), l)]
    for i in range(0, l):
        c = None
        for p in parts:
            if i >= len(p):
                continue
            current = p[i]
            if current == "?":
                continue
            if c is None:
                c = current
            elif c == current:
                continue
            else:
                return False

    return True


line = "".join(lines)
found = False
for l in range(1, len(line) + 1):
    if is_possible(l, line):
        ans += l
        break
print(ans)
# submit(ans, day=4, year=2026)
