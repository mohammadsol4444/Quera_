while True:
    m, n = map(int, input().split())

    if m == 0 and n == 0:
        break

    customer = list(map(int, input().split()))

    answer = 0

    for i in range(n):
        key = list(map(int, input().split()))

        valid = True

        for j in range(m):
            if key[j] > customer[j]:
                valid = False
                break

        if valid:
            answer += 1

    print(answer)
