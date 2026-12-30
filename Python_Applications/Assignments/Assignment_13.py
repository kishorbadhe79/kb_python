#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a program which accepts length and width of rectangle and prints area.

def RectangleArea(length, width):
    return length * width


#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a program which accepts radius of circle and prints area of circle.

def CircleArea(radius, pi = 3.14):
    return pi * radius * radius


#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a program which accepts one number and checks whether it is perfect number or not.
#    Input: 6     Output: Perfect Number

def CheckPerfect(no):
    total = 0
    for i in range(1, no):
        if no % i == 0:
            total += i
    return total == no


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a program which accepts one number and prints binary equivalent.
#    Input: 10     Output: 1010

def ToBinary(no):
    ans = ""
    while no > 0:
        ans = str(no % 2) + ans
        no = no // 2
    return ans


#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a program which accepts marks and displays grade.
#    >= 75 -> Distinction, >= 60 -> First Class, >= 50 -> Second Class, < 50 -> Fail

def DisplayGrade(marks):
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")


def main():
    length = int(input("Enter length : "))
    width = int(input("Enter width : "))
    Area = RectangleArea(length, width)
    print("Area of rectangle is", Area)

    radius = float(input("Enter radius : "))
    Area = CircleArea(radius)
    print("Area of circle is", Area)

    no = int(input("Enter number : "))

    if CheckPerfect(no):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

    Result = ToBinary(no)
    print("Binary is", Result)

    marks = int(input("Enter marks : "))
    DisplayGrade(marks)


if __name__ == "__main__":
    main()
