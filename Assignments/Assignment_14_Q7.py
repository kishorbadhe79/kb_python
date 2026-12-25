# 7. Write a lambda function which accepts one number and returns True if divisible by 5.
div_by_5 = lambda x : x % 5 == 0


def main():
    print(div_by_5(25))  # True


if __name__ == "__main__":
    main()
