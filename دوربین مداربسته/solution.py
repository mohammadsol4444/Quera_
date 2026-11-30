x1,y1=input().split(" ")
x2,y2=input().split(" ")
x3,y3=input().split(" ")
x1,y1,x2,y2,x3,y3=int(x1),int(y1),int(x2),int(y2),int(x3),int(y3)
a=0
b=0
if(x1==x2):
    a=x3
elif(x1==x3):
    a=x2
elif(x2==x3):
    a=x1
if(y1==y2):
    b=y3
elif(y1==y3):
    b=y2
elif(y2==y3):
    b=y1
print(a,b)

