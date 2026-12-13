n,m=input().split(" ")
n=int(n)
m=int(m)
count = 0
for i in range(0,n):
        a=input()
        for j in range(0,m):
                if(a[j]=="*"):
                    count+=1

print(count)
