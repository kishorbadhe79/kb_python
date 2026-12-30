
# 2. Write a program which accepts radius of circle and prints area of circle.

def CircleArea(radius, pi = 3.14):
    return pi * radius * radius


def main():
    radius = float(input("Enter radius : "))
    Area = CircleArea(radius)
    print("Area of circle is", Area)


if __name__ == "__main__":
    main()
