from aocd import get_data, submit

data = get_data(day=1, year=2026)

lines = [int(l) for l in data.splitlines()]

most_common = 0
most_common_count = 99999999
most_common2 = 0
most_common2_count = 99999999
most_common3 = 0
most_common3_count = 99999999
count = 1
lines.sort()
item = lines[0]
for line in lines[1:]:
    if item == line:
        count += 1
        continue
    if count < most_common_count:
        most_common3 = most_common2
        most_common3_count = most_common2_count
        most_common2 = most_common
        most_common2_count = most_common_count
        most_common = item
        most_common_count= count
    elif count < most_common2_count:
        most_common3 = most_common2
        most_common3_count = most_common2_count
        most_common2 = item
        most_common2_count = count
    elif count < most_common3_count:
        most_common3 = item
        most_common3_count = count
    print(item, count)

    item = line
    count = 1
    print(most_common, most_common2, most_common3)

if count < most_common_count:
    most_common3 = most_common2
    most_common3_count = most_common2_count
    most_common2 = most_common
    most_common2_count = most_common_count
    most_common = item
    most_common_count= count
elif count < most_common2_count:
    most_common3 = most_common2
    most_common3_count = most_common2_count
    most_common2 = item
    most_common2_count = count
elif count < most_common3_count:
    most_common3 = item
    most_common3_count = count

print(item, count)

item = line
count = 1
print(most_common, most_common2, most_common3)

ans = most_common3 * most_common2 * most_common
print(lines)
print(most_common, most_common2, most_common3, ans)
# submit(ans, day=1, year=2026)
