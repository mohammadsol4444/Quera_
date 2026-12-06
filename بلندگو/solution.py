string=input()
print(string)
for i in range(1,len(string)):
    char=string[i]
    s=char*i+string[i:]
    print(s)

