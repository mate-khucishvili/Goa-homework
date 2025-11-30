
# - Find the missing letter

# - Who likes it?
def likes(names):
    n = len(names)
    if n == 0:return "no one likes this"
    if n == 1:return f"{names[0]} likes this"
    if n == 2:return f"{names[0]} and {names[1]} like this"
    if n == 3:return f"{names[0]}, {names[1]} and {names[2]} like this"
    if n >= 4:return f"{names[0]}, {names[1]} and {n - 2} others like this"

# - Numerical Palindrome #1.5


# - Kebabize

# - Kebabize

# - Kebabize
def kebabize(st):
    result = ''
    for c in st:
        if c.isdigit():continue
        if c.isupper(): result += '-' + c.lower()
        else: result += c
    return result.lstrip('-')