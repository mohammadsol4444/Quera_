n, m = map(int, input().split())
grid = [input().strip() for _ in range(n)]
word = input().strip()
word_len = len(word)
count = 0

for row in grid:
    for i in range(m - word_len + 1):
        if row[i:i + word_len] == word:
            count += 1

for col in range(m):
    col_str = ''.join(grid[row][col] for row in range(n))
    for i in range(n - word_len + 1):
        if col_str[i:i + word_len] == word:
            count += 1

print(count)

