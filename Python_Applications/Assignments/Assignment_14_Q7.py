

# 7. Write a lambda function which accepts one number and returns True if divisible by 5.

# def is_div_by_5(x):
#     if x % 5 == 0:
#         return True
#     else:
#         return False


div_by = lambda x : x % 5 == 0


def main():
    print("is Divisible by 5 : ", div_by(25))  # True


if __name__ == "__main__":
    main()
