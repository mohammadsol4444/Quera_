import string
k=int(input())
if(k<0 or k>4000):
    print("Error")
string=""
for i in range(1,5001):
    string=string+str(i)
print(string[k-1])
