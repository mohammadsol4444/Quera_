weights = [int(x) for x in input().split()]
people = [0] * 4
iteration = 0

while 0 not in weights:
    people[iteration % 4] += 1
    if (iteration % 4) % 2 == 0:
        weights[0] -= 1
    else:
        weights[2] -= 1
    iteration += 1

print(*people)
