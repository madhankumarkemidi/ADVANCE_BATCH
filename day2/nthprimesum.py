def nthprime(n):
    p = 0
    i = 2
    while True:
        count = 0
        for j in range(2,int(i**0.5) +1):
            if i%j == 0:
                count = 1
                break
        if count == 0:
            p += 1
            if p == n:
                return i
        i += 1
def main():
    sum = 0
    n = int(input())
    while(n>0):
        d = n%10
        sum += nthprime(d)
        n= n//10
    print(sum)
if __name__ == "__main__":
    main()