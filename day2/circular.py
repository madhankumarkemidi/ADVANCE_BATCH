def isprime(n):
    c = 0
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            c += 1
    if c == 0:
        return 1
    else:
        return 0 
    
def rotate(x):
    t1 = x%10
    t2 = x//10
    n = t1*(10**(len(str(x))-1))+t2
    return n

def main():
    n = int(input())
    d = 0
    count = 0
    for i in range(len(str(n))):
        n = rotate(n)
        print(n)
        if isprime(n) == 1:
            count += 1
    if count == d:
        print("Circular prime")
    else:
        print("No")
if __name__ == "__main__":
    main()
        
        