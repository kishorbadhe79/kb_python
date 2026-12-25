def Display(*No):  
    print(No)         #variable Arguments type
    print(type(No))
    print(len(No))

def main():
    Display(10,20,30,40,50,"SS")

if __name__ == "__main__":
    main()

# homogenious Hedrogenest Mutable In-Mutable

# homogenious = all should same type
# Hedrogenest = all can be diffrent type --->> List & Tuple, Range, Set, Dict all can be this except STRING
# mutable = can read and write - List can be read and wright and modify
# Un-mutable = can read and write - Tuple cannont update 


# python == Hedrogenest == dynamic Type
#    List []     
#    Tuple ()
#    Str ""
#    range(x,y)
#   set {}
#   dict{"x" : 1, "y" : 2}