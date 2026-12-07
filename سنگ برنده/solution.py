n = int(input())
seen = set()
while n != 1:
    if n in seen:
        print("No")
        break
    seen.add(n)
    if n % 2 == 0:
        n //= 2
    else:
        n = 3 * n + 3
else:
    print("Yes")
