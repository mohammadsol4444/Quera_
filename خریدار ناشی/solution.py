n, m, k = map(int, input().split())
broken = set()

for _ in range(k):
    r, c = map(int, input().split())
    broken.add((r, c))

total_keys = n * m

if k % 2 == 1:
    print(0)  # already odd
else:
    found = False
    for r in range(1, n + 1):
        for c in range(1, m + 1):
            if (r, c) not in broken:
                print(1)
                print(r, c)
                found = True
                break
        if found:
            break
    if not found:
        print(-1)
