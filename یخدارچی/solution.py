T=int(input())
if(T<-272 or T>6000):
    print("Error")
else:
    if(T<0):
        print("Ice")
    elif(T>100):
        print("Steam")
    else:
        print("Water")

