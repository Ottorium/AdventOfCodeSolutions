from aocd import get_data, submit

data = get_data(day=8, year=2026)
lines = data.splitlines()

seed = lines[0].split(": ")[1]
pstart = int(lines[1].split(": ")[1])
plength = int(lines[2].split(": ")[1])

string = seed
n = 1
while len(string) <= (plength + pstart):
    sub = string[n - 1:2 * n - 1]
    string = string + sub[::-1]
    n += 1

print(string[pstart - 1:pstart + plength - 1])
# submit(ans, day=8, year=2026)
