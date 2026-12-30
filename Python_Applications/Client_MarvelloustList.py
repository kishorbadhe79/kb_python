import MarvellousList

def main():
    Data=[]
    size = int(input("How many Elements? "))
    print("please enter the elements")
    for i in range(size):
        No = int(input("insert number "))
        Data.append(No)
    
    Answer = MarvellousList.Summation(Data)

    print("Summation final total :", Answer)


if __name__ == "__main__":
    main()