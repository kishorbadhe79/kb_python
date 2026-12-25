
def Addition(No1, No2):
    Result = None               # None is not same as null
    Result = No1 + No2
    return Result

def main():
    Ans = Addition(10,11)
    print(Ans)

    Ans = Addition(10.2,11.5)
    print(Ans)

    Ans = Addition("Jay", "Ganesh")
    print(Ans)


if __name__ == "__main__":
    main()