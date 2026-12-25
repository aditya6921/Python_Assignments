def main():
    Marks = int(input("Enter the marks: "))
    if(0 < Marks and Marks < 100):
        if(Marks >= 75):
            print("Grade : Distinction")
        elif(Marks >= 60):
            print("Grade : First Class")
        elif(Marks >= 50):
            print("Grade : Second Class")
        else:
            print("Fail")
    else:
        print("Please enter the marks between 0-100")

if __name__ == "__main__":
    main()