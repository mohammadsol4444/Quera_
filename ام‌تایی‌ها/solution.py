def calculator(n, m, li):
    answer = 0
    sign = 1

    for i in range(0, n, m):
        group_sum = 0

        for j in range(i, min(i + m, n)):
            group_sum += li[j]

        answer += sign * group_sum
        sign *= -1

    return answer
