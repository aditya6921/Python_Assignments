def Print_Numbers(N):
    for i in range(N, 0, -1):
        print(i)


def main():
    Num = int(input("Enter the number: "))
    Print_Numbers(Num)


if __name__ == "__main__":
    main()