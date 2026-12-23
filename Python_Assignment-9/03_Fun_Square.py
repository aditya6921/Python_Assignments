def Square(A):
    sq = A * A
    return sq

def main():
    Num = int(input("Enter the Number: "))
    square = Square(Num)
    print("Square is: ",square)

if(__name__ == "__main__"):
    main()