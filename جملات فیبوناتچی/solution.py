n = int(input())

fib = [1, 2]

while fib[-1] <= n:
    fib.append(fib[-1] + fib[-2])

answer = []

for i in range(len(fib) - 2, -1, -1):
    if fib[i] <= n:
        n -= fib[i]
        answer.append(str(i + 1))

print(" ".join(answer))
