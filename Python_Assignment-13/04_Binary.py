def Binary_Equivalent(N):
    Binary = 0
    Place = 1

    while(N > 0):
        remaining = N % 2
        Binary = Binary + (remaining * Place)
        Place = Place * 10
        N = N // 2
    return Binary

def main():
    Num = int(input("Enter the number: "))
    Ans = Binary_Equivalent(Num)

    print("Binary equivalent is:", Ans)

if __name__ == "__main__":
    main()