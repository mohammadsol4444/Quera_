def fact(n):
    if(n==0):
        return 1
    return n*fact(n-1)
n=int(input())
if(n<1 or n>10):
    print("Error")
print(fact(n))
