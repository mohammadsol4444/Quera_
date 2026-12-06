days = ["shanbe", "1shanbe", "2shanbe", "3shanbe",
        "4shanbe", "5shanbe", "jome"]

dayscount = [0] * 7

for i in range(3):
    n = int(input())
    lessons = input().split()

    for day in lessons:
        index = days.index(day)
        dayscount[index] += 1

count = 0

for x in dayscount:
    if x == 0:
        count += 1

print(count)
