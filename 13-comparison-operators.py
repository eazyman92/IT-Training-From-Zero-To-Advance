"""
# Comparison operators are used to evaluate conditions and return a Boolean value (True or false)
# these operators serve as  the foundational logic behind a 
# conditional flow mechanisms such as if - else statments and loops.

5 > 5 ===> false
5 > = 5 ===> true
"""

# Types of Comparison operators
# 1. Equality operator [==] : In programming like python, we use double equal signs for "equal to"
# Note that a single equal sign in python means assignment. 
# that is we use it to assign a value to a variable.

age = 30 # a single equal sign (use to assign a value of 30 to age)

print(5 == 5)
print(5 == 3)

# 2. Not equal to [ != ]: this a not equal to operator and will give false if the two values compared are equal

print(5 != 5)
print(5 != 3)

# 3. Greater than operator [ > ] : This operator 
# only returns true if and only if the first value is greater than the last value.
print("*********************")
print(10 > 7)
print(5 > 5)
print(3 > 5)

# 4. less than operator [ < ] : This will return True if and only 
# the left side value is actually less than the value at the right side

print("**************")
print(5 < 3)
print(3 < 3)
print(7 < 10)

# 5. Greater than or equal to [ >= ]: This will return true if the left side value
# if greater or equal to the right side value

print("**********************")
print(5 >= 3)
print(5 >= 5)
print(7 >= 10)

# 6. Less than or equal to [ <= ]: This will return a true vale if the left side value
# is less than or equal to the right side value

print("****************")
print(5 <= 3)
print(5 <= 5)
print(7 <= 10)

# Note: The difference between Value Vs. Identity Comparison
"""
==> Vaules can be compared using the above operators such as (==) to check if 
    two values are truly equal to each other. This evaluates whether the data held
    by the two values are equivalent.

==> However, the keyword (is) is used to evaluate if two variables point to the
    exact same object of location in the computer memory.
"""

box1 = 5
box2 = 5
print("*****************")
print(box1 == box2)
print(box1 is box2)

print(id(box1))
print(id(box2))

list1 = [1, 2, 3]
list2 = [1, 2, 3]
list1 = list2
print("*****************")
print(list1 == list2)
print(list1 is list2)

print(id(list1))
print(id(list2))

# Character values can also be compared
print("Comparing character values.................")
print("a" == "a")
print("a" == "A")
print("c" == "f")
print("g" > "c")


x = 20
print(40 >= x)

# chain comparing: this is by comparing more two values
# in a chain comparison Python exeutes the code from left to righ
print("Chain comparison..................")
print(3 < 4 < 5)
print(3 < 6 < 5)

# Logic Operators: are used to combine conditional statements 
# and evaluate multiple expressions to return a boolean value (True or False)
# They are 3 types [ and, or, not]
# and ==> return true only if both conditions are true
# or ==> return true if at least one condition is false
# not ==> reverses the boolen value 
print("Logic Operator in action.........")
print(4 > 3 and 5 == 5)
y = 5
print(4 <= y and y < 5)
print(y == 5 and y < 7)
print(4 <= y or y < 5)
print(4 == y or y < 5)
print(3 <= y <= 7 and  5 == y)
print(3 <= y <= 7 and  5 != y)
print(3 <= y <= 7 or  5 == y)
print(3 <= y <= 7 or  5 != y)
print(not 5 == y)
print(not 5 != y)
print(not(3 <= y <= 7 or  5 != y))
print(not 3 <= y <= 7 or  5 != y)

# Precedence of logical operators 
# and is having higher preference than or in a multi-conditional statement
print(3 >= y and 5 != y or 4 < 10)
print(3 >= y or 5 != y and 4 < 10)
# to overide this prefence you can use parenthsis so that 
# the conditions inside the parenthesis will be executed first
print((3 >= y or 5 != y) and 4 < 10)