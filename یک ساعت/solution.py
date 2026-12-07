a, b = map(int, input().split())

if a > 24 or a < 0 or b < 0 or b >= 60:
    print("Invalid input!")
    exit(1)

if 13 <= a < 24:
    a -= 12
    if b != 0:
        b = 60 - b
elif 0 < a <= 12:
    a = 12 - a
    if b != 0 and a != 6:
        b = 60 - b
elif a == 12 or a == 0:
    if b != 0:
        b = 60 - b

h = str(a) if a > 9 else "0" + str(a)
m = str(b) if b > 9 else "0" + str(b)

print(h + ":" + m)

