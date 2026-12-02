import math
n=int(input())
m=int(input())
result=0
for i in range(-10,m+1):
    for j in range(1,n+1):
        k=int(math.pow(i+j,3))
        l=int(math.pow(j,2))
        result=result+int(k/l)
print(result)

