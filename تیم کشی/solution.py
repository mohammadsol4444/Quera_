a1=int(input())
b1=int(input())
a2=int(input())
b2=int(input())
a3=int(input())
b3=int(input())
n=0
if(a1>b1):
    n+=b1
elif(a1<=b1):
    n+=a1

if(a2>b2):
    n+=b2
elif(a2<=b2):
    n+=a2

if(a3>b3):
    n+=b3
elif(a3<=b3):
    n+=a3
print(n)
