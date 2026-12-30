# python demo.py --h 
# python demo.py --u 

import sys

def main():
    if (len(sys.argv) == 1):
        print("Blank - Unable to proceed")
        print("Use --h for getting HELP")
        print("Use --u for getting USAGE of Automation Script")
                                                                        #.... this is to inform user if no provide inputs .. .what needs to be done
        return

    if (len(sys.argv)==2):
        if (sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("for division enter 2 numbers separate by space")
            print(f"Example: python3 {sys.argv[0]} 21 7")
            return

        elif (sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"Usage: python3 {sys.argv[0]} 21 7")
            print("First argument : Any Integer")
            print("Second argument : Any Integer")
            return

        else:
            print("Invilid flag - inputs : use either --h or --u")
            return


    if(len(sys.argv) != 3):
        print("Invalid inputs.. check Arguments")
        return

    
    print("-"*37)
    print(" ---- LIONS Automations Systems ----")
    print("-"*37)

    No1 = int(sys.argv[1])

    No2 = int(sys.argv[2])

    Ans = No1 / No2 

    print("Division is : ", Ans)


    
    print(" ")
    print("-"*19)
    print("---- THANK YOU ----")
    print("-"*19)



if __name__ == "__main__":
    main()



    