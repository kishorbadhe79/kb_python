# 5. Write a lambda function which accepts one number and returns True if number is even otherwise False.
is_even = lambda x : x % 2 == 0


def main():
    print(is_even(8))  # True


if __name__ == "__main__":
    main()
