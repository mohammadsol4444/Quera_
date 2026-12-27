def get_digit(number, n):
    return number // 10**n % 10
    
def game(number):
    x = get_digit(number, 0)
    y = get_digit(number, 1)
    return abs(x - y)
