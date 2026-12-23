from Even_Odd_Module import Even_Odd

def main():
    Num = int(input("Enter the number: "))
    AnsEven,AnsOdd = Even_Odd(Num)
    print("Even numbers are: ",AnsEven)

if __name__ == "__main__":
    main()