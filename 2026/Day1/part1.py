from aocd import get_data, submit

data = get_data(day=1, year=2026)

data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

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
        most_common_count= count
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
print(lines)
print(most_common, most_common2, most_common3, ans)
# submit(ans, day=1, year=2026)
