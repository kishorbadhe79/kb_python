def CheckEven(No):
    return(No % 2 == 0)

def filterX(Task,Elements):
    Result = []
    for no in Elements:
        Ret = Task(no)

        if Ret == True:
            Result.append(no)
    return Result


def Increment(No):
    return No + 1

def MapX(Task, Elements):
    Result = []

    for no in Elements:
        ret = Task(no)
        Result.append(ret)
        
    return Result

    
def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :", Data)

    FData = list(filterX(CheckEven, Data))

    print("Data after Filter X : ", FData)
    
    MData = list(MapX(Increment, FData))

    print("Data after MAP X : ", MData)
        


if __name__ == "__main__":
    main()