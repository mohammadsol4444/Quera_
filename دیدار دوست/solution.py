def is_in(x0, y0, x1, y1, x2, y2):
    return (x1 <= x0 <= x2) and (y1 <= y0 <= y2)

if __name__ == "__main__":
    ans = 0
    xm, ym = map(int, input().split())
    xr, yr = map(int, input().split())
    n = int(input())
    
    for i in range(n):
        x1, y1, x2, y2 = map(int, input().split())
        if is_in(xm, ym, x1, y1, x2, y2) != is_in(xr, yr, x1, y1, x2, y2):
            ans += 1
    
    print(ans)

