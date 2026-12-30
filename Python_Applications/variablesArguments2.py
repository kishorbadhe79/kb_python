def Display(*No):  
    print(No)         #variable Arguments type
    print(type(No))
    print(len(No))

def main():
    Display(11,10.9,"RamKiran",True)

if __name__ == "__main__":
    main()
