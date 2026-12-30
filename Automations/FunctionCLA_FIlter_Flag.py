# python demo.py --h
import sys

def main():
    if (len(sys.argv) == 1):
        print("Blank - Unable to proceed")
        print("Use --h for getting HELP")
        print("Use --u for getting USAGE of Automation Script")
                                                                        #.... this is to inform user if no provide inputs .. .what needs to be done
        return
    

    if(len(sys.argv) != 3):
        print("Invalid inputs.. check Arguments")
        return

    No1 = int(sys.argv[1])

    No2 = int(sys.argv[2])

    Ans = No1 / No2 

    print("Division is : ", Ans)


if __name__ == "__main__":
    main()