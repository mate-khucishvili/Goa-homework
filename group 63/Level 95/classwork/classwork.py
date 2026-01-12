# Pyramid Array
def pyramid(n):
    a = []
    for i in range(n):
        a.append([1] * (i + 1))
    return a
#Triple trouble
def triple_double(num1, num2):
    n1 = str(num1)
    n2 = str(num2)

    for i in range(10):
        if str(i)*3 in n1 and str(i)*2 in n2:
            return 1
    return 0

#Backspaces in string - ??


# Are we alternate?
def is_alt(s):
    x = 0 if s[0] in "aeiou" else 1
    for i in range(len(s)):
        if i % 2 == x and s[i] not in "aeiou" or i % 2 != x and s[i] in "aeiou": return False
    return True
