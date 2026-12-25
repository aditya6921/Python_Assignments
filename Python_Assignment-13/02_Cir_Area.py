def Area(R,PI=3.14):
    Result = PI * R * R
    return Result

def main():
    Radius = float(input("Enter the Radius: "))
    Ans = Area(Radius)
    print("The Area of Circle is: ",Ans)

if __name__ == "__main__":
    main()