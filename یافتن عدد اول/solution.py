def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


n = int(input())
temp_n = n
b = 0
counter = 1
while (n > 0):
    b += n % 10
    n //= 10

i = temp_n
while True:
    i += 1
    if is_prime(i) and counter == b:
        print(i)
        break
    elif is_prime(i):
        counter += 1


