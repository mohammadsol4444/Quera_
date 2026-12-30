import math

n, s, d = map(int, input().split())


def find_position(x):
    q = n * n - x

    m = math.isqrt(q) + 1

    if m % 2 != n % 2:
        m += 1

    k = (n - m) // 2
    start = n * n - m * m + 1

    t = x - start

    if m == 1:
        return k, k

    # حرکت روی ضلع پایین، از چپ به راست
    if t < m:
        return n - 1 - k, k + t

    t -= m

    # حرکت روی ضلع راست، از پایین به بالا
    if t < m - 1:
        return n - 2 - k - t, n - 1 - k

    t -= m - 1

    # حرکت روی ضلع بالا، از راست به چپ
    if t < m - 1:
        return k, n - 2 - k - t

    t -= m - 1

    # حرکت روی ضلع چپ، از بالا به پایین
    return k + 1 + t, k


row1, col1 = find_position(s)
row2, col2 = find_position(d)

answer = []

# حرکت افقی
if col2 > col1:
    answer.append(f"{col2 - col1} R")
elif col2 < col1:
    answer.append(f"{col1 - col2} L")

# حرکت عمودی
if row2 < row1:
    answer.append(f"{row1 - row2} U")
elif row2 > row1:
    answer.append(f"{row2 - row1} D")

print("\n".join(answer))
