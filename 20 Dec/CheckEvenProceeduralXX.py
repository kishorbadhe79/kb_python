def checkEven(No):
    if(No % 2 == 0):
        # print("It is Even Number")
        return True
    else:
        # print("It is Odd Number")
        return False

Result = checkEven(11)

if (Result == True):
    print("it is Even Number")
else:
    print("it is ODD Number")
