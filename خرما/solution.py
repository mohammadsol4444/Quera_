
n, k = map(int, input().split())

if n > 1 and n < 2 * k:
    print("Impossible")
else:
    answer = []

    for i in range(k, 0, -1):
        for j in range(i, n + 1, k):
            answer.append(str(j))

    print(" ".join(answer))
