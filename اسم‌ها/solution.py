n=int(input())
names=[]
for i in range(0,n):
    name=input()
    names.append(name)
counts=[]
for name in names:
    s=set(name)
    l=len(s)
    counts.append(l)
counts.sort()
print(counts[len(names)-1])

