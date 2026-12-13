l = [6,4,9,3,3,4,6,4,9,7]
i = 0
j = len(l)-1
while i <= j:
    if l[i]%2 == 0:
        i += 1
    elif l[j]%2 != 0:
        j -= 1
    else:
        l[i],l[j] = l[j],l[i]
        i += 1
        j -= 1
print(l)