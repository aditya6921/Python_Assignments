def Print_Factors(N):
    i = 1
    while(i <= N):
        if(N % i == 0):
            print(i)

        i = i + 1

def main():
    Num = int(input("Enter the number: "))
    Print_Factors(Num)

if __name__ == "__main__":
    main()