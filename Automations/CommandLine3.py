import sys

def main():
    print(len(sys.argv))
    print(type(sys.argv)) 
                            # this both print will provide total number of arguments passed while executing 
                            # i.e. python3 CommandLine3.py 11 21 Pune 
                            # OUTPUT
                            # 4
                            # <class 'list'>


if __name__ == "__main__":
    main()