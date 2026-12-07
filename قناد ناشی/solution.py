k = int(input())

answer = 1
i = 2

while i * i <= k:
    if k % i == 0:
        answer *= i

        while k % i == 0:
            k //= i

    i += 1

if k > 1:
    answer *= k

print(answer)

