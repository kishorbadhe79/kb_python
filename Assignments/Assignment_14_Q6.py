

# 6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.

# def is_odd(x):
#     if x % 2 != 0:
#         return True
#     else:
#         return False

is_odd = lambda x : x % 2 != 0  # no need to write if else, as checking only Odd and so can get directly returns boolean

def main():
    print("is Odd : ", is_odd(19))  # True


if __name__ == "__main__":
    main()
