roman = {1:"I",4:"IV",5:"V",9:"IX",10:"X",40:"XL",50:"L",90:"XC",100:"C",400: "CD",
         500:"D",1000:"M"}
n = int(input())
for i in roman.keys():
    q = n//i
    
