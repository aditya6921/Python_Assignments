def Check_Vowel(Char):
    if(Char in "aeiouAEIOU"):
        print("Vowel")
    else:
        print("Consonant")


def main():
    Char = input("Enter a character: ")
    Check_Vowel(Char)


if __name__ == "__main__":
    main()