def Sum(N):
    sum = 0
    for i in range(N+1):
        sum = sum + i
    return sum

def main():
    Num = int(input("Enter the number: "))
    Ans = Sum(Num)
    print("Sum of N natural number is:",Ans)

if __name__ == "__main__":
    main()