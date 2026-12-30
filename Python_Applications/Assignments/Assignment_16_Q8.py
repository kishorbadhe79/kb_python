
# 8. Write a program which accepts number from user and prints that number of "*" on screen.
#    Input: 5     Output: * * * * *

# some how % sign showing at the end in terminal

def PrintStars(no):
    for i in range(no):
        print("*", end=" ")



def main():
    no = int(input("Enter number : "))
    PrintStars(no)
 

if __name__ == "__main__":
    main()
