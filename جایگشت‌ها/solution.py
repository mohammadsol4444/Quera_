n = int(input())
a = [int(input()) for _ in range(n)]
res = []
for i in range(n, 0, -1):
    res.insert(a[i - 1], i)
print(",".join(map(str, res)))

