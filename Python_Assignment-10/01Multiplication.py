def Multiplication(n):
    for i in range(1,11):
        print(n,"x",i,"=",n*i)
    

def main():
    Num = int(input("Enter the number: "))
    Multiplication(Num)


if __name__ == "__main__":
    main()