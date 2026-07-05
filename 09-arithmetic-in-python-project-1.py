""""
    This project invloves creating a program that solves a linear equation involving
    two variables. 
    Ex. a1X + b1Y = c1 ----- (i)
        a2X + b2Y = c2 ----- (ii)

        
"""

# this inputs functions collect the values of a1,a2b1,b2,c1, and c2
a1 = float(input("What is the value of a1? "))
b1 = float(input("What is the value of b1? "))
c1 = float(input("What is the value of c1? "))
a2 = float(input("What is the value of a2? "))
b2 = float(input("What is the value of b2? "))
c2 = float(input("What is the value of c2? "))

# formulae for deriving X and Y
X = ((c1*b2) - (b1*c2)) / ((a1*b2) - (b1*a2))
Y = ((a1*c2) - (c1*a2)) / ((a1*b2) - (b1*a2))

print(f"The value of X and Y from the equations are: {X} and {Y}")
