# 1. Write a program which accepts one character and checks whether it is vowel or consonant.
#    Input: a     Output: Vowel

def CheckVowel(ch):
    if ch in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonant")


def main():
    ch = input("Enter one character : ")
    CheckVowel(ch)


if __name__ == "__main__":
    main()
