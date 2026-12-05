n = int(input())

row = n // 2
col = (n % 2) + row

result = (row + 1) * (col + 1)
print(result)

