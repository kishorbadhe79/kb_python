def Addition(No1, No2):
    Result = None
    Result = No1 + No2
    return Result 


def main():
    # Ans = Addition(10,11) ---- >> Positiona
    # Ans = Addition(No2=10, No1=11) ---- >> Keyword 
    Ans = Addition(10,11)
    print(Ans)


if __name__ == "__main__":
    main()