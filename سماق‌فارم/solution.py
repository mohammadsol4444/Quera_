n = int(input())
a = list(map(int, input().split()))

answer = False

for i in range(n):

    # بررسی حالت قله
    peak = True

    for j in range(1, i + 1):
        if a[j] < a[j - 1]:
            peak = False

    for j in range(i + 1, n):
        if a[j] >= a[j - 1]:
            peak = False

    if peak:
        answer = True

    # بررسی حالت دره
    valley = True

    for j in range(1, i + 1):
        if a[j] > a[j - 1]:
            valley = False

    for j in range(i + 1, n):
        if a[j] <= a[j - 1]:
            valley = False

    if valley:
        answer = True

if answer:
    print("Yes")
else:
    print("No")
