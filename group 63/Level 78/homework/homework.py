#1 - To square(root) or not to square(root)
def square_or_square_root(arr):
    result = []  

    for num in arr:  
        root = num ** 0.5  
        
        if root == int(root): 
            result.append(int(root)) 
        else:
            result.append(num ** 2)  

    return result 

#2 - Sum Mixed Array
def sum_mix(arr):
    total = 0
    for item in arr:
        total += int(item)
    return total

#3 - Logical calculator
def logical_calc(array, op):
    if array == op:
        return False
    elif array == op:
        return True
    elif array == op:
        return True
    else:
        return False

#4 - simple calculator
def calculator(x, y, op):
    if op == '+':
        return x + y
    elif op == '-':
        return x - y
    elif op == '*':
        return x * y
    elif op == '/':
        return x / y
    else:
        return "unknown value"

#5 - If you can't sleep, just count sheep!!
def count_sheep(n):
    result = ""
    for i in range(1, n + 1):
        result += str(i) + " sheep..."
    return result