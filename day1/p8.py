
'''
for i in range(1,8,2):
    print(" "*(7-i)+"* "*i)'''
n = 7
for k in range(1,n+1,2):
    for i in range((n-k)//2):
        print(" ",end=" ")
    for j in range(k):
        print("*",end=" ")
    print()
    