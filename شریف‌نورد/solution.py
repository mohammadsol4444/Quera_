n, m, c = map(int, input().split())

cards = list(map(int, input().split()))
queries = list(map(int, input().split()))

seats = [0] * n
answer = [0] * (n + 1)

for i in range(1, n + 1):
    seat = cards[i - 1] - 1
    count = 0

    while seats[seat] != 0:
        seat = (seat + c) % n
        count += 1

        if count >= n:
            print("Impossible")
            exit()

    seats[seat] = i
    answer[i] = seat + 1

for student in queries:
    print(answer[student], end=" ")

