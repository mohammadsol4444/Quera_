a, b, c, d, e, f = map(int, input().split())

def fits(x, y):
    return (x <= a and y <= b) or (x <= b and y <= a)

if fits(d, e) or fits(d, f) or fits(e, f):
    print("zende mimuni")
else:
    print("dari mimiri")
