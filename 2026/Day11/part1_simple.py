from aocd import get_data

acc = 2026
for line in get_data(day=11, year=2026).splitlines():
    exec(line if "if" not in line else line + " else acc")
print(acc)
