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


    print("Division is : ", Ans)


if __name__ == "__main__":
    main()