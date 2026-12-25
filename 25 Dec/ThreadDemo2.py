import threading


def Demo():
    print("inside Demo : ", threading.get_ident())


def main():
    print("inside Main : ", threading.get_ident())
    Demo()

if __name__ == "__main__":
    main()