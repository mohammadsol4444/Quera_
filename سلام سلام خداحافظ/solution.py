n = int(input())
names = input().split()

if n < 0 or n > 50:
    exit()

for i in range(1, n + 1):
    for j in range(i - 1, 0, -1):
        print(names[i - 1] + ": salam " + names[j - 1] + "!")

for i in range(1, n + 1):
    print(names[i - 1] + ": khodafez bacheha!")
    for j in range(i + 1, n + 1):
        print(names[j - 1] + ": khodafez  " + names[i - 1] + "!")
