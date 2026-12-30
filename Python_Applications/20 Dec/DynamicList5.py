def Summation(ValueS):
    Summ = 0
    for x in ValueS:
        Summ = Summ + x
    print("ValueS", Summ)



def main():
    Data=[]
    size = int(input("How many Elements? "))
    print("please enter the elements")
    for i in range(size):
        No = int(input("insert number "))
        Data.append(No)
    
    Ans = Summation(Data)

    print("Summation final total :", Ans)


if __name__ == "__main__":
    main()