import threading

def Demo():
    print("inside DEMO : ", threading.get_ident())


def Hello():
    print("inside HELLO : ", threading.get_ident())


def main():
    print("inside MAIN : ", threading.get_ident())
    
    t1 = threading.Thread(target=Demo)
    t2 = threading.Thread(target=Hello)
    
    t1.start()
    t2.start()

if __name__ == "__main__":
    main()