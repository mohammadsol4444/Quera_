n=int(input())
results=[]
for i in range(0,n):
    a,b,c,d=[int(x) for x in input().split(" ")]
    if(a+c>b+d):
        results.append("perspolis")
    elif(a+c<b+d):
        results.append("esteghlal")
    else:#draw
        if(b>c):
            results.append("esteghlal")
        elif(c>b):
            results.append("perspolis")
        else:
            results.append("penalty")
for r in results:
    print(r)
