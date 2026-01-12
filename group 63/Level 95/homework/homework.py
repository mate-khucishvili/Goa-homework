# Is a number prime?
def is_prime(num):
    if num <= 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False

    i = 3
    while i * i <= num:
        if num % i == 0:
            return False
        i += 2

    return True

# Break camelCase
def solution(s):
    result = ""
    for i in s:
        if i.isupper():
            result += " " + i
        else:
            result += i
    return result

# Take a Ten Minutes Walk
def is_valid_walk(walk):
    if len(walk) != 10:
        return False

    x = 0  
    y = 0  

    for i in walk:
        if i == 'n':
            y += 1
        elif i == 's':
            y -= 1
        elif i == 'e':
            x += 1
        elif i == 'w':
            x -= 1

    return x == 0 and y == 0