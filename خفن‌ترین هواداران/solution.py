n = input()
count_p = [0]
p,k = 0,0
for i in n:
    if(i == '0'):
        p += 1
        count_p.append(p)
    elif(i == '1'):
        p = 0
print(max(count_p))
