# 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.
long_names = lambda names : list(filter(lambda name : len(name) > 5, names))


def main():
    print("Long names :", long_names(["Python", "Java", "Marvellous", "Pune"]))


if __name__ == "__main__":
    main()
