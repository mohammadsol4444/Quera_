n = int(input())
a = list(map(int, input().split()))
total = sum(a)

def check(k):
    target = total // k
    s = 0
    cnt = 0
    for v in a:
        s += v
        if s > target:
            return False
        if s == target:
            s = 0
            cnt += 1
    return cnt == k

for k in range(n, 0, -1):
    if total % k == 0 and check(k):
        print(k)
        break
