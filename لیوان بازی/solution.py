n, x = input().split()
for _ in range(int(n)):
    a, b = input().split()
    if x == a:
        x = b
    elif x == b:
        x = a
print(x)
