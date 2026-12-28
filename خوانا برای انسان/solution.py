T=int(input())
numbers=[]
for t in range(0,T):
    n=int(input())
    numbers.append(n)
for n in numbers:
    if(n>=0 and n<1024):
        print(f"{n}B")
    else:
        n=n//1024
        if(n>=0 and n<1024):
            print(f"{n}KiB")
        else:
            n=n//1024
            print(f"{n}MiB")
