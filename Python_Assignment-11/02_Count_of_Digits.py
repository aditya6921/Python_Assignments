def Count_Digits(n):
    count = 0
    while(n > 0):
        n = n // 10
        count = count + 1
    return count

def main():
    Num = int(input("Enter the number: "))
    Ans = Count_Digits(Num)
    print("Count of digits is:", Ans)

if __name__ == "__main__":
    main()