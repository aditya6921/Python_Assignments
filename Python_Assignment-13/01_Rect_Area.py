def Area(l,w):
    Result = l * w
    return Result

def main():
    Length = float(input("Enter the length of the triangle: "))
    Width = float(input("Enter the width of the triangle: "))
    Ans = Area(Length,Width)
    print("The Area of Rectangle is: ",Ans)

if __name__ == "__main__":
    main()