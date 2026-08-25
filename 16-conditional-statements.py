"""# if conditions
pass_mark = 60
if pass_mark >= 80:
    print("You Passed")
if pass_mark < 80:
    print("You Failed")"""

"""# else statement
pass_mark = 60
if pass_mark >= 80:
    print("You Passed")
else:
    print("You Failed")"""

##### grading
"""
pass_mark = 72
if pass_mark >= 90:
    print("Your Grade is A")
elif pass_mark >= 85 and pass_mark <= 89:
    print("Your Grade is B+")
elif pass_mark >= 80 and pass_mark <= 84:
    print("Your Grade is B-")
elif pass_mark >= 70 and pass_mark <= 79:
    print("Your Grade is C")
else:
    print("Your Grade is F")

    """

# Conditional statements allow our program to make decision.
# The idea is that if something is true, do this: otherwise, do something else.

age = 20
if age >= 18:
     print("You are an adult")  

# here Python checks if age >= 18 which is true, then the indented code runs
# Note: Python uses indentation to define the body of code (if statement) 
"""
Basic  Syntax
if condition(s):
    # code to run if the condition true
"""
# Note that colon at the end of the condition is required.

# Those conditions are Boolean expressions
# ex x == y, 50 < 100, 0, 1, "high" is "low"
print(bool("x" == "y"))
print(bool(50 < 100))
print(bool(0))
print(bool(1))
print(bool(None))
print(bool(""))
print(bool("abc"))
print(bool(" "))

# any expression that can be resulted to True or false is considered a Bool exp
# In general, in an if statement, if the condition is true the block of code is executed
# if statement is a standalone ie, you can use it alone to make a decision without using other conditional statements

# We can have multiple if statements
"""score = float(input("What is your score? "))
# if score >= 90 the result is "Exellent"
if score >= 90:
    print("Excellent")
# if score is between 80 and 89 the result is very good
if score >= 80 and score <= 89:  # if 80 <= score <= 89
    print("Very Good")
# if score in between 70 and 79 the result is good
if score >= 70 and score <= 79:
    print("Good")
if score < 70:
    print("Fail")"""

## if / else condition (if statement and else statement)
# sometimes we may need two possible outcomes that's where if/else statemsnts come in.
"""
Syntax
if condition:
    # code execute if condition is true
else:
    # code execute if condition is false
"""
# Adult/Minor checker
age = 18
if age >= 18:
    print("Adult")
else:
    print("Minor")


# Ex check if a number is even or odd (use if/else)
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# if / elif /else ==> we use this when we have more than two possibilities
"""
Syntax 
if condition1:
    # code executes if true
elif condition2:
    # code executes if true
elif condition3:
    # code executes if true 
.
.
.
elif condition(n):
    # code executes if true
else:
    # code executes when all the above conditions are false
"""

# Ex grading system

score = 50
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

# Note that conditional statements will be executed from top to bottom

score = 87
if score >= 60:
    print("D")
elif score >= 70:
    print("C")
elif score >= 80:
    print("B")
elif score >= 90:
    print("A")
else:
    print("F")

# The codes above shows that the conditional statements are executed from top to bottom
# As you can see that even though the score is 87 which should be "B" but the program
# prented "D" since the first if statement checks for the codition score >= 60
# and it finds that to be true and the indented code low it got executed and
# the rest of the condition statement are aborted and hence the program 
# stops to check for other conditions

# The best to do this is by using 2 or more boolean expressions to check for every condition
# Multiple Conditions with and ==> to achieve this
score = 63
if score >= 60 and score <= 69:
    print("D")
elif score >= 70 and score <= 79:
    print("C")
elif score >= 80 and score <= 89:
    print("B")
elif score >= 90:
    print("A")
else:
    print("F")

# Multiple conditions with or (Here at least one condition has to be true)
day = "Friday"
if day == "Friday" or day == "Monday":
    print("We are still in the midweek")

temperature = 39
exp_fever = False
if temperature > 37 or exp_fever:
    print("The patient temperature is high")

# condition with not
is_logged_in = False
if not is_logged_in:
    print("You are logged in")

# combining logical operators
age = 25
has_id = True
banned = True

if age >= 18 and has_id and not banned:
    print("Grant Entry Access")
else:
    print("Deny Entry Access")


# Nested if statements
# if a condition contains another condition under it
age = 25
has_id = True
banned = False
if age >= 18:
    if has_id:
        if not banned:
            print("Entry Allowed")

# Note: Your code becomes ugly as your nested if statements grow
# However we can simplify this by connecting the conditions through and
# if age >= 18 and has_id and not banned:

## Truthy and Falsy Values
# At time python doesn't require conditions to true or false
# It considers some values truthy or falsy
# Here are some falsy values to take note of
# False, None, 0, 0.0, "", [], {}, (), set()  ==> all of these are falsy values

name = ""
if name:
    print("Name Provided")
else:
    print("No name provided")


figure = None
if name:
    print("Figure Provided")
else:
    print("No figure provided")

user = []
if name:
    print("User exist")
else:
    print("User not exist")

# Conditional Expression ==> this is by write your conditional statement just in one-line of code
# Ex1
age = 20
if age >= 18: 
    print("Adult")
else:
    print("Minor")
# However we can write these line od codes in just one line ==> That is what we call
# conditional expression
# Syntax
# value_if_true if condition else value_if_fales

print("***************************************")
age =15
status = "Adult" if age >= 18 else "Minor"
print(status)

# use this to check if a number is even or odd
number = 746467861
print("even" if number % 2 == 0 else "odd")

# Conditional logic with Membership
# in & not in
# This is use to check a value/element in a collection
print("############################")
grade7 = ["Alice", "Kudus", "John", "Basit", "Esther"]
name = "Alice"
"""if name in grade7:
    print("You are in Grade 7")
else:
    print("You are not is Grade 7")"""
print("You are in Grade 7" if name in grade7 else "You are not is Grade 7")

# Conditional logic with Operator
# is & not is
# Ex
result = "B"
if result is "A":
    print("Excellent")

if result is not "A":
    print("Not Excellent")

value = None  # a variable with no value
if value is None:
    print("No value")

