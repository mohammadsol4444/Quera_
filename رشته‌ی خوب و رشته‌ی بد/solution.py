
s = input()
t = input()
n = int(input())

if len(s) > n or t in s:
    print(-1)
else:
    c = 'a'

    if t[0] == 'a':
        c = 'b'

    result = c * (n - len(s)) + s

    print(result)
