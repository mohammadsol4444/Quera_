string=str(input())
arr=string.split(" ")
n=int(arr[0])
string=""
for i in range(1,n+1):
    string+="copy of "
string+=str(arr[1])
print(string)
