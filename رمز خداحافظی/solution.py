t = int(input())

for i in range(t):
    a = list(map(int, input().split()))

    if(sum(a[:3]) == sum(a[3:])):
        print("Possible")
    else:
        print("Impossible")
