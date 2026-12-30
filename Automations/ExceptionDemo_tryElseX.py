def main():

    Ans = 0
    try:
        print("enter 1st number : ")
        No1 = int(input())

        print("enter 2nd number : ")
        No2 = int(input())

        Ans = No1 / No2 

    except ZeroDivisionError:
        print("Unable to devide by 0 ")

    except ValueError:
        print("Unable to devide by non integer like A - Z")

    else:
        print("Division is : ", Ans)

    finally:
        print("Inside Finally block to execute always even if except or else")


if __name__ == "__main__":
    main()