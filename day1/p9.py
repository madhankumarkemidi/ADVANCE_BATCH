n = 4
for i in range(1,n*2):
    if i <= n:
        print("*"*i)
    else:
        print("*"*(2*n-i))
'''n = 4
for k in range(1,2*n):
  for i in range(1,n+1):
    if k <= n:
      if i<=k:
        print("*",end=" ")
      else:
        print(" ",end=" ")
    else:
      if i <= (2*n)-k:
        print("*",end=" ")
      else:
        print(" ",end=" ")
  print()
'''