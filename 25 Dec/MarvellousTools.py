def filterX(Task,Elements):
    Result = []
    for no in Elements:
        Ret = Task(no)

        if Ret == True:
            Result.append(no)
    return Result



def MapX(Task, Elements):
    Result = []

    for no in Elements:
        ret = Task(no)
        Result.append(ret)
        
    return Result



# 3,5,7,9.... addition
def ReduceX(Task, Elements):
    Ret = 0
    for no in Elements:
        Ret = Task(Ret, no)

