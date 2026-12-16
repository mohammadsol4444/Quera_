a1, a2, a3 = map(int, input().split())
b1, b2, b3 = map(int, input().split())
c1, c2, c3 = map(int, input().split())

p1 = a1 + 2 * a2 + a3
p2 = b1 + 2 * b2 + b3
p3 = c1 + 2 * c2 + c3

powers = [p1, p2, p3]
print(powers.index(max(powers)) + 1)
