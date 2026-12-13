s1 = input()
s2 = input()
d = {}
k = "Anagrams"
for i in s1:
    d[i] = d.get(i,0)+1
for i in s2:
    d[i] = d.get(i,2)-1
for i in d.values():
    if i != 0:
        k = "Not Anagrams"
        break
print(k)
