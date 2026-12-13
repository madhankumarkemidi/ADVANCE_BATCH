s = input()
i = 0
j = len(s)-1
r = "Palindrome"
while i < j:
    if s[i] != s[j]:
        r = "Not Palindrome"
        break
    i += 1
    j -= 1
print(r)
    
    

