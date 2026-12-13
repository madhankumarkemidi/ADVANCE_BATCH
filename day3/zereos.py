l = [1,0,0,2,0,3,0,4]
r = []
for i in l:
    if i != 0:
        r.append(i)
for i in l:
    if i == 0:
        r.append(i)
    
print(r)