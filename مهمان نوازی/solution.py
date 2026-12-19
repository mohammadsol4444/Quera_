n, d = map(int, input().split())
animals = list(map(int, input().split()))

animals.sort()

count = 0
i = 0

while i < n:
    start = animals[i]
    count += 1

    while i < n and animals[i] <= start + d:
        i += 1

print(count)
