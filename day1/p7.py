'''for i in range(1,6):
  print(" "*(5-i)+"* "*i)
'''
n = 5
for k in range(1,n):
    for i in range(n-k):
        print(" ",end=" ")
    for j in range(k):
        print("* ",end=" ")
    print()

