n, b = map(int, input().split())
output = ""
if (b > 10):
    base_letters = [str(i) for i in range(10)]
    base_letters.extend([chr(ord("A")+i) for i in range(b-10)])
else:
    base_letters = [str(i) for i in range(b)]

if (n < b):
    print(base_letters[n])
else:
    while (n >= b):
        mod = n % b
        output += base_letters[mod]
        n //= b
    output += base_letters[n]

    print(output[::-1])
