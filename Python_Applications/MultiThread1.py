# learning Multi Threading in Python
#----- SERIAL PROCESSING EXAMPLES -----#

def  Add (A,B):
    Ans = A + B
    print("Addition is :",Ans)


def  Sub (A,B):
    Ans = A - B
    print("Subtraction is :",Ans)


def main():
    print("Main thread started")

    Add(10,11)
    Sub(11,10)

    print("Main thread Terminated")


if __name__ == "__main__":
    main()