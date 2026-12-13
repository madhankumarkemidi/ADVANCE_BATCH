l = [1,2,3,4,5,6,7,8,9]
def isprime(n):
    if n <2:
        return False
    p = True
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            p = False
    return p
i = 0
j = len(l)-1
while i <= j:
    if isprime(l[i]):
        i += 1
    elif not isprime(l[j]):
        j -= 1
    else:
        l[i],l[j] = l[j],l[i]
        i += 1
        j -= 1
print(l)
