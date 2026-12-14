
while True:
    income = int(input())

    if income == 0:
        break

    if income <= 1000000:
        tax = 0
    elif income <= 5000000:
        tax = income * 0.10
    else:
        tax = income * 0.20

    net_income = income - tax
    print(int(net_income))
