
n, m = map(int, input().split())
k = int(input())

grid = [[0 for j in range(m)] for i in range(n)]

# مشخص کردن محل بمب ها
for i in range(k):
    r, c = map(int, input().split())
    grid[r - 1][c - 1] = '*'

# محاسبه تعداد بمب های اطراف هر خانه
for i in range(n):
    for j in range(m):

        if grid[i][j] == '*':
            continue

        count = 0

        # بررسی 8 خانه اطراف
        for di in range(-1, 2):
            for dj in range(-1, 2):

                if di == 0 and dj == 0:
                    continue

                ni = i + di
                nj = j + dj

                # بررسی محدوده جدول
                if 0 <= ni < n and 0 <= nj < m:
                    if grid[ni][nj] == '*':
                        count += 1

        grid[i][j] = count

# چاپ جدول
for i in range(n):
    print(*grid[i])

