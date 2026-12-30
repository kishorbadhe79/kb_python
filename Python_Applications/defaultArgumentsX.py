def Area(Radius, PI = 3.14):        #  PI = 3.14) is example of "Default" type of Arguments 
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    Ans= Area(10.5)
    print(Ans)

    Ans= Area(10.5,7.5)
    print(Ans)

    Ans= Area(PI=7.5, Radius=10.5)
    print(Ans)

if __name__ == "__main__":
    main()