import sys

line = ''.join(sys.stdin.readline().split())

left, c = line.split('=')
a, b = left.split('+')

def complete(pattern, value):
    if value < 0 or value > 10**9:
        return None

    s = str(value)

    pos = pattern.index('#')
    prefix = pattern[:pos]
    suffix = pattern[pos + 1:]

    if len(s) < len(prefix) + len(suffix):
        return None

    if not s.startswith(prefix) or not s.endswith(suffix):
        return None

    middle = s[len(prefix):len(s) - len(suffix)]

    return prefix + middle + suffix


if '#' in a:
    value = int(c) - int(b)
    result = complete(a, value)

    if result is None:
        print(-1)
    else:
        print(result, '+', b, '=', c)

elif '#' in b:
    value = int(c) - int(a)
    result = complete(b, value)

    if result is None:
        print(-1)
    else:
        print(a, '+', result, '=', c)

else:
    value = int(a) + int(b)
    result = complete(c, value)

    if result is None:
        print(-1)
    else:
        print(a, '+', b, '=', result)
