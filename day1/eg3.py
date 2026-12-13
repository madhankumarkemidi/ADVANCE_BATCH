'''
for k in range(1,5):
  for i in range(1,6):
    if k+i <= 5:
      print("$",end=" ")
    else:
      print("@",end=" ")
  print()
'''
for k in range(4,0,-1):
    for i in range(1,6):
        if i <= k:
            print("$",end=" ")
        else:
            print("@",end=" ")
    print()
