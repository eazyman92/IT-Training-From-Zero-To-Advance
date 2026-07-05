# input() ===> input function is used to collect data from users through the Keyboard 
# a print function displays an output while an input function collects inuput 
# data from the users

# It is one of the most importnt function in python because it takes input from the users

# Syntax of input function: input(argument): The argument just helps to describe
# the input data that the program is collecting from then users
# Ex: input("What is your name?: ")

# input that ask for your class
my_class = input("Which class are you?: ")

print(f"I am in {my_class}")

# input that asks for your Name 
name = input("What is your name? ")
print(F"My name is {name}")
print(type(name))

# Anything time an input() is used
# Python program will purse the program
# Because it is waiting for the user to provide an input
# It will then store the entered value 
# it wil return the value as a "STRING" 
# This means that by default the the output value of an input function is a string 

age = input("Enter your age: ")
print(F'You are {age} years old!')
print(type(age))

# FOr us to convert the age to a integer we need to use the variable casting method
age = int(input("Enter your age: "))  # A string can be converted to a int only if its a number
print(F'You are {age} years old!')
print(type(age))


# You can also collect data like a price value 
price = float(input("Enter your price: "))
print(f"The price you entered is: {price:.2f}")
print(type(price))


# Basic Calcuation
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
add_nums = num1 + num2
print(add_nums)
print(num1 + num2)


# input validation
age = input("enter age: ")

if age.isdigit():
    age = int(age)
    print(f"Your age is {age}")
else:
    print("Hey, you can only provide numbers")


