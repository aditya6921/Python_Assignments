def SumOfDigit(N):
    totalSum = 0
    while(N > 0):
        remaining = N % 10
        
        totalSum = totalSum + remaining
        N = N/10
    return totalSum

def main():
    Num = int(input("Enter the number: "))
    Ans = int(SumOfDigit(Num))
    print("Sum of digits is: ",Ans)

if __name__ == "__main__":
    main()