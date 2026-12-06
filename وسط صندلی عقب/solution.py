left = None
right = None
middle = None

for _ in range(4):
    name, door = input().split()
    if door == 'U':
        continue
    elif door == 'L':
        if left is None:
            left = name
        else:
            middle = left
            left = name
    elif door == 'R':
        if right is None:
            right = name
        else:
            middle = right
            right = name

print(middle)

