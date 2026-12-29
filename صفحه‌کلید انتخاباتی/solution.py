n = int(input())
caps = False
res = []

for _ in range(n):
    key = input()
    if key == "CAPS":
        caps = not caps
    else:
        res.append(key.upper() if caps else key)

print("".join(res))
