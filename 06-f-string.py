
# f-string (Formatted String) it helps us to directly use a variable or expression 
# directly in a string or argument of our print function.


name = "Hamed"   # a string
age = 20         # an integer
print("The man's name is ", name, "and he is", age, "years old") # normal formatting way
print("The man's name is " + name + " and he is " +  str(age) +  " years old") # normal way


# f-string will easily accommodate this 
# formate [f".........."] or [F".........."]
# variable and expression are declared using curly brackets {} directly in the f-string
print(f"The man's name is {name} and he is {age} years old") # variables in the f-string
print(f"The sum of the two numbers is {4 + 7}")     # expression in the f-string
5

x = 50
y = -43
print("The sum of the two nums is", x+y) # old way
print(f"The sum of the two nums is {x+y}")  # the f-string way


name = "Mr Jack"
score = 85    # 85%
print(name, "your score is " + str(score)+"%")  # output: Mr Jack your score is 85% ~> old way 
print(F"{name} your score is {score}%")  # using f-string


# Formating of numbers using f-string
# rounding a num to a certain decimal place
# pi = 3.145629   in 6 d.p 
# round it up to 2 d.p pi = 3.15

pi = 3.145629
print(f"The value of pi in 2 dp is {pi:.2f}")
print(f"The value of pi in 3 dp is {pi:.3f}")
print(f"The value of pi in 4 dp is {pi:.4f}")

# f = float and the nums in front of f is the decimal place
print(F"The value of pi in 0 dp is {pi:.0f}") # 0 decimal place == 3

# Thousand separator
cash = 10000000000
print(f"{cash:,}")    

funds = 1253679439.7356
print(f"${funds:,.2f}")

# witdth and alignment formating with f-string
num = 32
print(f"{num:10}")
print(f"{num:<10}")
print(f"{num:>10}")
print(f"{num:^10}")


# with fill characters
print(f"{num:*^10}")
print(f"{num:*>10}")
print(f"{num:@<10}")


# controlling signs in front of a number
x = 30   # output it as +30
y = -50
print(f"{x:+}") # hey always show me the signs
print(f"{y:+}")

print(f"{x:-}") # this is default
print(f"{y:-}")

# Padding with Zero
z = 36  # output it as 00036
print(f"{z:05}")
print(f"{z:0>5}")



# Percentage formatting
p = 0.045   # 0.045 = 4.5%
d = 20      # 20 = 2000%
print(F'{p:.1%}')
print(f'{d:.0%}')

# Converting to different numbers bases
# Solve this equation: 404(base x) = 343(base 6)

gig = 6   # 6 is base 10 ===>   110 (base 2)
print(f"{gig:b}")

number = 367
print(f"{number:b}")  # converts 367 to number in base 2
print(f"{number:o}") # converts 367 to base 8
print(f'{number:x}')  # converts 367 to base 16 (Hexadecimal)

# Scientific notation (a x 10 ^ x) e = exponent
print(f"{number:.2e}")

