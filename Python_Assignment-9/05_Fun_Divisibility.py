def Divisible(n):
    
    if(n % 3 == 0 and n % 5 == 0):
        return True
    else:
        return False

def main():
    
    Num = int(input("Enter the Number: "))

    chkdiv = Divisible(Num)
    if(chkdiv == True):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

if(__name__ == "__main__"):
    main()