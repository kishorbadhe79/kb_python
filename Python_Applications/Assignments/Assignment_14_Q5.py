
# 5. Write a lambda function which accepts one number and returns True if number is even otherwise False.


# def is_even(x):
#     if x % 2 == 0:
#         return True
#     else:
#         return False


is_even = lambda x : x % 2 == 0  # reffered from external sites


def main():
    print("is Even : ", is_even(10))  # True


if __name__ == "__main__":
    main()
