def factorial(N):
    fact = 1
    for i in range(1,N+1):
        fact = fact * i
    return fact

def main():
    Num = int(input("Enter the number: "))
    Ans = factorial(Num)
    print("Factorial is: ",Ans)

if __name__ == "__main__":
    main()