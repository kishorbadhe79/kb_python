def Display(Name, Marks, Age):
    print("Students Mame:", Name)
    print("Students Marks:", Marks)
    print("Students Age:", Age)

def main():
    # Display("Rahul",78.90,34) 
    Display(Age = 34, Name="Rahul", Marks=78.90)
    #(Age = 34, Name="Rahul", Marks=78.90) this Keyword Argument

    # Display(Name="Pooja", Age=36, 99.00 ) -- > Not allowed to have Postion or Keyword combination
    Display(Name="Pooja", Age=36, Marks=99.00 )

if __name__ == "__main__":
    main()