s = input()
a = []
r = ""
for k in range(len(s)):
    if s[k].isalpha():
        a.append(s[k])
a = a[::-1]
i = 0
j = 0
while i < len(s):
    if s[i].isalpha():
        r += a[j]
        j += 1
        i += 1
    else:
        x = ""
        while i<len(s) and s[i].isdigit():
            x += s[i]
            i += 1 
        r += x[::-1]
print(r)

