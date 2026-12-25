#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a lambda function which accepts one number and returns square of that number.
square = lambda x : x * x

#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a lambda function which accepts one number and returns cube of that number.
cube = lambda x : x * x * x

#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a lambda function which accepts two numbers and returns maximum number.
maximum = lambda a, b : a if a > b else b

#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a lambda function which accepts two numbers and returns minimum number.
minimum = lambda a, b : a if a < b else b

#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a lambda function which accepts one number and returns True if number is even otherwise False.
is_even = lambda x : x % 2 == 0

#---------------------- QUESTION & ANSWER 6 -----------------------------#

# 6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.
is_odd = lambda x : x % 2 != 0

#---------------------- QUESTION & ANSWER 7 -----------------------------#

# 7. Write a lambda function which accepts one number and returns True if divisible by 5.
div_by_5 = lambda x : x % 5 == 0

#---------------------- QUESTION & ANSWER 8 -----------------------------#

# 8. Write a lambda function which accepts two numbers and returns addition.
add = lambda a, b : a + b

#---------------------- QUESTION & ANSWER 9 -----------------------------#

# 9. Write a lambda function which accepts two numbers and returns multiplication.
multiplication = lambda a, b : a * b

#---------------------- QUESTION & ANSWER 10 -----------------------------#

# 10. Write a lambda function which accepts three numbers and returns largest number.
# largest = lambda a, b, c : 


def main():
    print(square(5))             # 25
    print(cube(3))                  # 27
    print(maximum(10, 20))            # 20
    print(minimum(10, 20))              # 10
    print(is_even(8))                # True
    print(is_odd(8))                  # False
    print(div_by_5(25))              # True
    print(add(10, 20))                  # 30
    print(multiplication(4, 5))        # 20
 #  print(largest(11, 45, 30))  


if __name__ == "__main__":
    main()
