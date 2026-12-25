def Check_Palindrome(N):
    Original = N
    Reverse = 0
    while(N > 0):
        remaining = N % 10
        Reverse = (Reverse * 10) + remaining
        N = N // 10

    if(Original == Reverse):
        return True
    else:
        return False


def main():
    Num = int(input("Enter the number: "))
    Ans = Check_Palindrome(Num)

    if(Ans):
        print("Number is Palindrome")
    else:
        print("Number is not Palindrome")

if __name__ == "__main__":
    main()