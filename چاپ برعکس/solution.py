result="";
count= 0;
while(True):
        n=int(input())
        if(n==0):
            break
        if(count==0):
            result=str(n)
        else:
            result=str(n)+'\n'+ result;
        count+=1
print(result)

