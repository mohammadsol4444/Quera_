n=int(input())
string=input()
stringarr=string.split(" ")
resultarr=stringarr[n-1::-1]
result=""
for arr in resultarr:
    result=result+arr+" "
print(result)

