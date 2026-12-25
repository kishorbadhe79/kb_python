import threading

def main():
    print("inside Main : ", threading.get_ident())

if __name__ == "__main__":
    main()