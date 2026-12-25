#Function type of Arguments -  "Positional", "Keyword", "Default" 


def Display(Name, Marks, Age):
    print("Students name:", Name)
    print("Students Marks:", Marks)
    print("Students Age:", Age)

def main():
    Display("Rahul",78.90,34)
    Display("Pooja",90.89,32)

if __name__ == "__main__":
    main()