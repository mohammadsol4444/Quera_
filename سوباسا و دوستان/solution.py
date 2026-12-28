def check(ax):
    if(ax==sorted(ax)):
        return True
        
n,a,b=map(int,input().split(" "))
ai=input().split(" ")

invalid,aval,dovom=0,0,0
ax=[]

for i in ai:
    x=int(i)
    if(0<x<=45+a):
        aval+=1
        ax.append("AVAL")
    elif(45<=x<=90+b):
        dovom+=1
        ax.append("DOVOM")
    else:
        invalid+=1

if(invalid==0 and check(ax)==True):
    print("YES")
else:
    print("NO")
