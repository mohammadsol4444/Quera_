from collections import deque

n = int(input())

m = n * (n - 1) // 2

# شماره‌گذاری هر مسابقه
def get_id(a, b):
    if a > b:
        a, b = b, a

    return a * (2 * n - a - 1) // 2 + (b - a - 1)


# هر مسابقه حداکثر دو یال خروجی دارد
adj1 = [-1] * m
adj2 = [-1] * m

indegree = [0] * m

# ساخت گراف
for i in range(n):
    p = list(map(int, input().split()))

    for j in range(n - 2):
        u = get_id(i, p[j] - 1)
        v = get_id(i, p[j + 1] - 1)

        if adj1[u] == -1:
            adj1[u] = v
        else:
            adj2[u] = v

        indegree[v] += 1


# مرتب‌سازی توپولوژیک
q = deque()

dp = [1] * m

for i in range(m):
    if indegree[i] == 0:
        q.append(i)

processed = 0
answer = 0

while q:
    u = q.popleft()
    processed += 1

    answer = max(answer, dp[u])

    for v in (adj1[u], adj2[u]):
        if v != -1:
            dp[v] = max(dp[v], dp[u] + 1)

            indegree[v] -= 1

            if indegree[v] == 0:
                q.append(v)


# بررسی وجود دور
if processed != m:
    print(-1)
else:
    print(answer)
