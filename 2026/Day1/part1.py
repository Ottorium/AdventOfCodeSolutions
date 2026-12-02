from aocd import get_data, submit

data = get_data(day=1, year=2026)

lines = [int(l) for l in data.splitlines()]

most_common = 0
most_common_count = 0
most_common2 = 0
most_common2_count = 0
most_common3 = 0
most_common3_count = 0
item = 0
count = 0
lines.sort()
for line in lines:
    if item == line:
        count += 1
        continue
    if count > most_common_count:
        most_common3 = most_common2
        most_common3_count = most_common2_count
        most_common2 = most_common
        most_common2_count = most_common_count
        most_common = item
        most_common_count = count
    elif count > most_common2_count:
        most_common3 = most_common2
        most_common3_count = most_common2_count
        most_common2 = item
        most_common2_count = count
    elif count > most_common3_count:
        most_common3 = item
        most_common3_count = count
    item = line
    count = 0

ans = most_common3 * most_common2 * most_common
print(ans)
# submit(ans, day=1, year=2026)
