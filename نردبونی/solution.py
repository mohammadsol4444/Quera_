import math
def gcd_n(a,b):
    s=0
    if(b==0):
        return a
    elif(a==0):
        return b
    elif(a==0 and b==0):
        return False
    r=1
    while(r!=0):
        r=a%b
        a=b
        b=r   
    return a
#main
a=int(input())
b=int(input())
if(a>math.pow(10,9) or b>math.pow(10,9)):
    print("Error")
else:
    if(a>b):
        print(gcd_n(abs(a),abs(b)))
    else:
        print(gcd_n(abs(b),abs(a)))
