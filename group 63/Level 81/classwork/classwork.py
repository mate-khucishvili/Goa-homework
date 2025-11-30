# 7 kyu
# 1 - Frequency sequence
def freq_seq(s, sep):    
    result = []
    
    for i in s:
        result.append(str(s.count(i)))
        
    return sep.join(result)

# 2 - reverseIt
def reverse_it(data):
    if type(data) in [int, str, float]:
        return type(data)(str(data)[::-1])
    return data
# 3 - Find missing numbers
def find_missing_numbers(arr):
    if arr == []: return []
    res=[]
    one = arr[0]
    last = arr[-1]
    for i in range(one, last + 1):
        if i not in arr:
            res.appen

# 6 - Only Duplicates
# https://www.codewars.com/kata/5a1dc4baffe75f270200006b
# ვერ გავიგე