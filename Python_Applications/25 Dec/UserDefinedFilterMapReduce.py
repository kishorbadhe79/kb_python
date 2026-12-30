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




def Addition(A,B):
    return A + B

# 3,5,7,9
def ReduceX(Task, Elements):
    Ret = 0
    for no in Elements:
        Ret = Task(Ret, no)


    
def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input Data :", Data)

    FData = list(filterX(CheckEven, Data))

    print("Data after Filter X : ", FData)  # 2,4,6,8
    
    MData = list(MapX(Increment, FData))

    print("Data after MAP X : ", MData)     # 3,5,7,9

    RData = ReduceX(Addition, MData)

    print("Data after REDUCE X : ", RData)  # 24



if __name__ == "__main__":
    main()