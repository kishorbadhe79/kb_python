from Arithematic import Addition, Substraction

def main():
    value1 = int(input("Enter First number: "))
    value2 =  int(input("Enter Second number: "))

    Ans = Addition(value1, value2)
    print("Addition is :" , Ans)

    Ans = Substraction(value1, value2)
    print("Substraction is :" , Ans)


if __name__ == "__main__":
    main()
