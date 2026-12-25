def Perfect_Number(N):
    total = 0
    i = 1

    while(i < N):
        if(N % i == 0):
            total = total + i
        i = i + 1

    if(total == N):
        return True
    else:
        return False


def main():
    Num = int(input("Enter the number: "))
    Ans = Perfect_Number(Num)

    if(Ans):
        print("Number is Perfect Number")
    else:
        print("Number is not Perfect Number")

if __name__ == "__main__":
    main()