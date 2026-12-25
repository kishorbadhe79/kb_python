
def Calculate(dataCalc):
    pass


def main():
    Data=[]

    size = int(input("How many Elements? "))

    print("please enter the elements")

    for i in range(size):
        No = int(input("insert number "))
        Data.append(No)

    print("User Entered data :", Data)

    Calculate(Data)


if __name__ == "__main__":
    main()