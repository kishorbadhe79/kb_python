# 6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.
is_odd = lambda x : x % 2 != 0


def main():
    print(is_odd(8))  # False


if __name__ == "__main__":
    main()
