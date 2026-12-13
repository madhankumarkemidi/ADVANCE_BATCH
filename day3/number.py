roman = {'I': 1, 'IV': 4, 'V': 5, 'IX': 9, 'X': 10, 'XL': 40, 'L': 50, 'XC': 90, 'C': 100, 'CD': 400,
         'D': 500, 'M': 1000}
s = input()
n = 0
for i in range(len(s)-1):
    if roman[s[i]] >= roman[s[i+1]]:
        n += roman[s[i]]
    else:
        n -= roman[s[i]]
n += roman[s[len(s)-1]]
print(n)

