a, b, c = map(int, input().split())

matrix1_rows, matrix1_cols = a, b
matrix2_rows, matrix2_cols = b, c

matrix1 = []
matrix2 = []

# ماتریس اول را می‌خوانیم
for _ in range(matrix1_rows):
    row = list(map(int, input().split()))
    matrix1.append(row)

# ماتریس دوم را می‌خوانیم
for _ in range(matrix2_rows):
    row = list(map(int, input().split()))
    matrix2.append(row)

# حاصلضرب ماتریس‌ها
result_matrix = []
for i in range(matrix1_rows):
    result_row = []
    for j in range(matrix2_cols):
        result_cell = sum(matrix1[i][k] * matrix2[k][j] for k in range(matrix1_cols))
        result_row.append(result_cell)
    result_matrix.append(result_row)

# چاپ ماتریس حاصلضرب
for row in result_matrix:
    print(*row)
