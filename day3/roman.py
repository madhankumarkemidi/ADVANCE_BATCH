roman = {1:"I",4:"IV",5:"V",9:"IX",10:"X",50:"L",100:"C",
         500:"D",40:"XL",90:"XC",400: "CD",1000:"M"}
ex= [1,4,5,9,40,50,90,400,500]
n = int(input())
r = ""
while n > 0:
    divisor = 10**(len(str(n))-1)
    digit = n//divisor
    if digit*divisor in ex:
        r += roman[digit*divisor]
    else:
        r += digit*roman[divisor]
    n = n-digit*divisor
print(r)

    

