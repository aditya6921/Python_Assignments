import Even_Odd_Module as eo

def main():
    Num = int(input("Enter the number: "))
    AnsEven,AnsOdd = eo.Even_Odd(Num)
    print("Odd numbers are: ",AnsOdd)

if __name__ == "__main__":
    main()