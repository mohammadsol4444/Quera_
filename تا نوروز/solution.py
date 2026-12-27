d = input()

e = d.split("/")

days = 365

if int(e[1]) <= 6:
    days -= 5 * 30 + 29
    days -= (6 - int(e[1])) * 31
    days -= 31 - int(e[2])
elif int(e[1]) <= 11:
    days -= 29
    days -= (11 - int(e[1])) * 30
    days -= 30 - int(e[2])
else:
    days -= 29 - int(e[2])

print(365 - days + 1)
