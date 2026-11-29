n=int(input())
max=0
if(n<1 or n>10):
    print("Error")
string=input()
a=string.split(" ")
for i in range(0,n):
    b=int(a[i])
    if(b>max):
        max=b
print(max)

