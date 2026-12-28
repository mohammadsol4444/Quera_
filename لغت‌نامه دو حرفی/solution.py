def generate_strings(n):
    from itertools import product
    strings = []
    length = 1
    while len(strings) < n:
        for p in product('ab', repeat=length):
            strings.append(''.join(p))
            if len(strings) == n:
                return strings
        length += 1

def find_nth_string(n):
    strings = generate_strings(n)
    nth_string = strings[n-1]
    return nth_string[-1]

n = int(input())

print(find_nth_string(n))
