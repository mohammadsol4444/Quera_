import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    x = int(data[1])
    k = int(data[2])
    print((k - 1) * x)

if __name__ == "__main__":
    solve()
