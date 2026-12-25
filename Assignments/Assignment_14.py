#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a lambda function which accepts one number and returns square of that number.
# def square(x):
#    return x * x

square = lambda x : x * x

#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a lambda function which accepts one number and returns cube of that number.
# def cube(x):
#    return x * x * x

cube = lambda x : x * x * x

#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a lambda function which accepts two numbers and returns maximum number.
# def maximum(a, b):
#    if a > b:
#        return a
#    else:
#        return b

maximum = lambda a, b : a if a > b else b  # reffered from external sites

#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a lambda function which accepts two numbers and returns minimum number.
#def minimum(a, b):
#    if a < b:
#        return a
#    else:
#        return b

minimum = lambda a, b : a if a < b else b  # reffered from external sites

#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a lambda function which accepts one number and returns True if number is even otherwise False.
# def is_even(x):
#     if x % 2 == 0:
#         return True
#     else:
#         return False

is_even = lambda x : x % 2 == 0  # reffered from external sites

#---------------------- QUESTION & ANSWER 6 -----------------------------#

# 6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.
# def is_odd(x):
#     if x % 2 != 0:
#         return True
#     else:
#         return False

is_odd = lambda x : x % 2 != 0  # no need to write if else, as checking only Odd and so can get directly returns boolean

#---------------------- QUESTION & ANSWER 7 -----------------------------#

# 7. Write a lambda function which accepts one number and returns True if divisible by 5.
# def is_div_by_5(x):
#     if x % 5 == 0:
#         return True
#     else:
#         return False

div_by = lambda x : x % 5 == 0

#---------------------- QUESTION & ANSWER 8 -----------------------------#

# 8. Write a lambda function which accepts two numbers and returns addition.
# def add(a, b):
#     return a + b

add = lambda a, b : a + b

#---------------------- QUESTION & ANSWER 9 -----------------------------#

# 9. Write a lambda function which accepts two numbers and returns multiplication.
# def multiplication(a, b):
#     return a * b

multiplication = lambda a, b : a * b

#---------------------- QUESTION & ANSWER 10 -----------------------------#

# 10. Write a lambda function which accepts three numbers and returns largest number.
def largest(a, b, c):
    if a > b and a > c:
        return a
    elif b > c:
        return b
    else:
        return c


# largest = lambda a, b, c :        .... # not sure if this can be done correctly with a single expression 


def main():
    print(square(5))  # 25
    print(cube(3))  # 27
    print(maximum(10, 20))  # 20
    print(minimum(10, 20))  # 10
    print("is Even : ", is_even(10))  # True
    print("is Odd : ", is_odd(19))  # True
    print("is Divisible by 5 : ", div_by(25))  # True
    print(add(10, 20))  # 30
    print(multiplication(4, 5))  # 20
    print(largest(11, 45, 30))  # 45


if __name__ == "__main__":
    main()
