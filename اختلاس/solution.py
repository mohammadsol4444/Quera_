n = int(input())
a = {}
for i in range(n):
    p,m = input().split(" ")
    m = int(m)
    if(p in a.keys()):
        a[p] += m
    else:
        a[p] = m
a = sorted(a.items(),key = lambda x:x[1] , reverse=True)
print(a[0][0])
