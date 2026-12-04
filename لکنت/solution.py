words=input()
count=1
for letter in words.upper():
    if(letter=='T'):
        count*=2
    elif(letter=='D'):
        count*=2
    elif(letter=='F' or letter=='L'):
        count*=2
print(count)

