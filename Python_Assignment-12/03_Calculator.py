def Addition(A, B):
    return A + B

def Subtraction(A, B):
    return A - B

def Multiplication(A, B):
    return A * B

def Division(A, B):
    return A / B


def main():
    Num1 = int(input("Enter first number: "))
    Num2 = int(input("Enter second number: "))

    print("Addition is:", Addition(Num1, Num2))
    print("Subtraction is:", Subtraction(Num1, Num2))
    print("Multiplication is:", Multiplication(Num1, Num2))
    print("Division is:", Division(Num1, Num2))


if __name__ == "__main__":
    main()