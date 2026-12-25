
def ChkPrimeornot(n):
    if n <= 1:
        return False
    
    for i in range(2,n):
        if n % i == 0:
            return False

    return True


def main():
    Num = int(input("Enter the number: "))
    check = ChkPrimeornot(Num)

    if(check == True):
        print("Prime Number")
    else:
        print("Not Prime Number")

if __name__ == "__main__":
    main()