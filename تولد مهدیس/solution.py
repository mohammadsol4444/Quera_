n = int(input())

a, b = map(int, input().split())
c, d = map(int, input().split())

if a > b:
    a, b = b, a

# اگر دو برش گیلاس مشترک داشته باشند
if len({a, b, c, d}) < 4:
    print(3)
else:
    # بررسی قرار گرفتن یکی از c و d بین a و b
    if (a < c < b) != (a < d < b):
        print(4)
    else:
        print(3)
