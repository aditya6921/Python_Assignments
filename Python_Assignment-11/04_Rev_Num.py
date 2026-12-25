def ReverseNumber(N):
    reverse = 0
    while(N > 0):
        remaining = N % 10
        reverse = (reverse * 10) + remaining
        N = N // 10
    return reverse


def main():
    Num = int(input("Enter the number: "))
    Ans = ReverseNumber(Num)
    print("Reverse of number is:", Ans)


if __name__ == "__main__":
    main()