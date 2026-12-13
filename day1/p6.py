for i in range(5,0,-2):
    print(" "*(5-i)+"* "*i)
'''
n = 7
for k in range(n,0,-2):
    for i in range((n-k)//2):
        print(" ",end=" ")
    for j in range(k):
        print("*",end=" ")
    print()
'''