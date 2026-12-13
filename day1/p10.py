'''
n = 4
for i in range(1,n*2):
    if i <= n:
        print(" "*(n-i)+"*"*i)
    else:
        print(" "*(i-n)+"*"*(2*n-i))
'''
n = 4 
for k in range(1,n*2):
    for i in range(1,n+1):
        if k <= n:
            if i <= n-k:
                print(" ",end=" ")
            else:
                print("*",end=" ")
        else:
            if i <= k-n:
                print(" ",end=" ")
            else:
                print("*",end=" ")
    print()           

