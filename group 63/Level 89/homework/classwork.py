# Dashatize it
def dashatize(n):
    n = str(abs(n))
    res = ""

    for i in n:
        if int(i) % 2:
            res += f"-{i}-"
        else:
            res += i

    return res.strip('-').replace('--','-')

# Numerical Palindrome #1.5
def palindrome(num, s):
    if type(num) == str or type(s) == str or num < 0 or s < 0: return "Not valid"
    result = []

    while len(result) < s:
        if num >= 10 and str(num)[::-1] == str(num):
            result.append(num)
        num += 1
    return result
# Alphabet Slices - ? ვერ გავაკეთე

# Reverse Vowels In A String - ? ვერ გავაკეთე

# Reverse Vowels In A String - ? ვერ გავაკეთე