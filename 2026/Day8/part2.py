from aocd import get_data, submit

data = """Seed: abcde
Password start: 60
Password length: 8"""
data = get_data(day=8, year=2026)
lines = data.splitlines()

seed = lines[0].split(": ")[1]
pstart = int(lines[1].split(": ")[1]) + 100_000_000_000_000
plength = int(lines[2].split(": ")[1])

string = seed
n = 1
while len(string) <= (plength + pstart):
    sub = string[n - 1:2 * n - 1]
    if len(string) < 50_000_000:
        string = string + sub[::-1]
    else:
        break
    n += 1

offset = len(seed)
for n in range(0, 100000000000000000):
    offset = offset + n
    if offset > pstart - 15_000_000:
        sub = string[n - 1:2 * n - 1][::-1]
        n += 1
        sub2 = string[n - 1:2 * n - 1][::-1]
        n += 1
        sub3 = string[n - 1:2 * n - 1][::-1]
        n += 1
        sub4 = string[n - 1:2 * n - 1][::-1]
        far_string = sub + sub2 + sub3 + sub4
        break

s = pstart - 1 - offset
l = pstart + plength - 1 - offset
print(far_string[s - 2:l - 2])
# submit(ans, day=8, year=2026)
