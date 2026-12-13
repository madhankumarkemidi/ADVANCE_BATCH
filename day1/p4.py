for k in range(1,5):
    for i in range(1,5):
        if i >= k:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
for k in range(1,5):
    for i in range(1,5):
        if i < k:
            print(" ",end=" ")
        else:
            print("*",end=" ")
    print()
for k in range(4,0,-1):
    for i in range(1,5):
        if i+k >= 5:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(4,0,-1):
  print(" "*(4-i),end=" ")
  print("*"*i)
'''

