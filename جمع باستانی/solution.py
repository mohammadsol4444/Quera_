finger = int(input())
hands = int(input())
a = int(input())
b = int(input())

k = finger * hands
total = a + b

if total == 0:
    print(0)
elif total % k == 0:
    print(k)
else:
    print(total % k)
