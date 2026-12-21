n, m = map(int, input().split())

answer = 0
differences = []

for i in range(n):
    a, b = map(int, input().split())

    answer += b
    differences.append(a - b)

differences.sort(reverse=True)

for i in range(min(n, m)):
    answer += differences[i]

print(answer)
