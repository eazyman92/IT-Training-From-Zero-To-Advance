# Arithmetic in python helps us the do mathematical calculations using 
# number and operators

# Python mainly uses [Numerical Data Types] for arithmetic operations
# such as -Integer, -Float, and -Complex numbers

# ex of Integer
age = 25

# ex of float
price = 60.60

# ex of a complex number 
is_complex = 2 + 3j

# Arithmetic Operators -- there are several Arithmetic operators

"""
        1. Addition = [+] ==> 5 + 3 = 8
        2. Substration = [-]  ==> 5 - 3 = 2
        3. Multiplication = [*] ==> 5 * 3 = 15
        4. Division = [/] ==> 5 / 3 = 1.66666666
        5. Floor Division [//] ==> 5 // 3 = 1,  9//2 = 4
        6. Modulus [%] ==> 5 % 3 = 2 (the remainder when 5 is diveded 3)
        7. Exponent [**] ==> 5 ** 3 = 125 (5*5*5 = 125)

"""

# variables to use for exercise
a = 5 
b = 3
c = 2

# Addition [+]
print(a+b)

# Subtraction
print(a-b)

# Multiplication
print(a*b)

# Division
print(a/b)

# Floor Division
print(5//3)

# Modulus
print(5%3)  # 5 / 3 = 1 Remainder 2

# Exponentiation
print(5**3)   # 5^3 = 5 x 5 x 5 = 125
print(100**0.5)  # This return the square root of 100

# Order Operations in Python Programming
# This also follows the standand rule maths [BODMAS/PEMDAS]

# The PEMDAS Hierarchy Rule (From highest priority to the lowest)
"""
        1. Parenthesis [()] ==> This is the highest precedence and everything in a bracket must be resolved first before anything else
        2. Exponent [**] ==> The next to consider is exponent (power or square root operation)
                # Note: Exponentiation is Right to Left Associativity: This means when having 2 operators
                # with the same strength/precedence level, Python will use associativity to determine
                # the direction of execution.
                # Ex. 3**2**3 ==> 3**(2**3) ==> 3**8
        3. Multiplication, Division, Floor Division, Modulus - all are group together with equal strength
                Note: These operations are left to right associativity
                # Ex. 3*4//5*2/8%5 ==> (3*4)//5*2/8%5 ==> (12//5)*2/8%5 ==> (2*2)/8%5 ==> 4/8%5 ==> 0.5%5 
        4. Addition & Substraction -- both have equal strength too but they are the lowest arithmetic prioritized
                Note: Addition and Subtraction are also left to right associativity
                Ex. 5-2+3 ==> (5-2)+3 ==> (3) + 3 ==> 6
"""

# Ex1: Multplication is highly prioritized than Addition
res = a + b * c
print(res)  # 5+3*2 ==> 5+(3*2) ==> 5+6 ==> 11
print(a-b/2)  # 5-3/2 ==> 5-(3/2) ==> 5-1.5 ==> 3.5
print(a+b%c)  # 5+3%2 ==> 5+(3%2) ==> 5+1 ==> 6
print(b-a//c) # 3-5//2 ==> 3-(5//2) ==> 3-2 ==> 1

# Ex2: Exponentiation is prioritized than multiplication
print(a*b**c)  # 5*3**2 ==> 5*(3**2) ==> 5*9 ==> 45
print(a/b**c)  # 5/3**2 ==> 5/(3**2) ==> 5/9 ==> 0.555....

# Ex3: Exponentiation is right to left assiciativity
print(a**b**c)   # 5**3**2 ==> 5**(3**2) ==> 5**9 ==> 1,953,125

# Ex4. Multiplication and Co. are left to right associativity
print(a*b*c)   # 5*3*2 ==> (5*3)*2 ==> 15*2 ==> 30
print(a/b/c)   # 5/3/2 ==> (5/3)/2 ==> 1.6666667/2 ==> 1.833333...
print(a//b//c)  # 5//3//2 ==> (5//3)//2 ==> 1//2 ==> 0
print(a%b%c)    # 5%3%2  ==>  (5%3)%2  ==> 2%2 ==> 0
print(a%c*b//c)  # 5%2*3//2 ==> (5%2)*3//2  ==> 1*3//2 ==> 3//2 ==> 1

# Ex5: Addition and Subtraction are leftto right associativity
print(a+b+c)  # 10
print(a-b-c)  # 0
print(a+b-c)  # 6
print(a-b+c)  # 4

# Ex.6: Parenthensis has the highest priority ammong all

res1 = a*(c/b+a)//b  # 5*(2/3+5)//3 ==> 5*(5.666667)//3 ==> 28.3333....//3 ==> 9.0
print(res1)



