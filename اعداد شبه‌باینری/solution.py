n = int(input())

total = 0

for i in range(1, n):
    if n % i == 0:
        total += i

if total > 0 and (total & (total - 1)) == 0:
    print(1)
else:
    print(0)
