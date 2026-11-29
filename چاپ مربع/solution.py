n=int(input())
if(n<1 or n>10):
    print("Error")
for i in range(1,n+1):
        if(i==1 or i==n):
            print("*"*n)
        else:
            print("")
            print("*"+" "*(n-2)+"*")

