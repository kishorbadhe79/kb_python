def CheckEven(No):
    return(No % 2 == 0)

def filterX(Task,Elements):
    Result = []
    for no in Elements:
        Ret = Task(no)

        if Ret == True:
            Result.append(no)
    return Result

    
def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :", Data)

    FData = list(filterX(CheckEven, Data))

    print("Data after Filter : ", FData)


if __name__ == "__main__":
    main()