# Collection ==> is a data structure used to store multiple values in a single variable
#Instead of having
x = 2
age = 15
name = "Umar"

# All these can be grouped in a collection like a list
values_and_name = [2, 5, "Umar"]
# Collections are also termed at times as Advance Data Types
# Types of Collections
# BAsically we should have 4 collections but string we also be considered here
# because it is a collection characters with some similar methods that are
# applicable the other collections
# 1. String, 2. List, 3. Tuple, 4. Set, 5. Dictionary
 # String ==> This is a collection characters. 
 # It is immutable. B/C once created you cannot change it.
 # It contains only text and characters and they are homogenous (characters only)
 # String stores ordered characters

# String Creation 
name = "easy"
address = 'St 34, House 78'
empty_string = ""   # Initialze am string
print(type(name))
print(type(address))
print(type(empty_string))

# A string as a collection
# Python sees a string as a sequence characters
# Each chr has its own position in the sequence
# The position of each chr is the string is called "index"

word = "python"
# left indexing ==> position from left to right. Here the 1st chr starts with 0 index
# 2nd = 1, 3rd = 2, 4th = 3 etc
print(word[0])
print(word[1])
print(word[2])
print(word[3])
print(word[4])
print(word[5])

# right indexing ==> position of chr from right to left. The last chr which is your 1st chr
# from right moving to left has an index of [-1], second to the last [-2], the next [-3] etc

print(word[-1])
print(word[-2])
print(word[-3])
print(word[-4])
print(word[-5])
print(word[-6])

print(word[0] == word[-6])
print(word[3] == word[-1])

# Slicing of strings
# This means to just some part or even all parts of a string
# string[start-indx:stop-indx] Note: start-indx is inclusive while stop-indx is exclusive
# eg: word = "python" ===> word[0:3] Output ==> pyt
print(word[0:3])
print(word[2:3])
print(word[1:5])
print(word[-3:])
print(word[:3])
print(word[:])
print(word[:-1])
# we can slice a string with a step
print(word[0:5:2]) # ==> pto
print(word[::3])  # p, y, t, h, o, n ==> ph

# Reversing of a Sting
# to reverse a string we use a negative step of -1
print(word[::-1])
figure = "3457"
print(figure[::-1])

# Why are strings Immutable?
# word = "python"
#word[0] = "G"
#print(word)
# we cannot modify the string b/c once created it's not modifiable. hence, they are Immutabel

# String Operators ==> string support some operators
# Addition (+) ==> Concatenation
first_name = "Jack"
last_name = "John"
full_name = first_name + " " + last_name
print(full_name)

# string multiplication
greet = "Hi"
print(greet * 6)

print("=" * 30)

# Membership operators
# operator ==> in or not in
message = "I love coding in Python"
print("Python" in message)
print("java" in message)
print("java" not in message)

# String Comparison ==> strings are comparable using (==)
print("apple" == "apple")
print("Apple" == "apple") # this is False b/c "A" is not equal to "a". Python is case-sensitive

# length of a string
# length of a string determined using the len() function
# Length of a string is the number of characters in the string
text = "Examination"
print(len(text))

# Note that we cannot add/concatenate a string value with a number
age = 10
message = "I am " + str(age)
print(message)
print(F"I am {age}") # better way of formating string

# Type conversions with strings
# we convert string to a number data type if the characters are digits 
age = "20"  # str data type
age = int(age)  # int data type by conversion using int() function
print(type(age))

code = "424rs"
#code = int(code)
#print(code)

price = '76.25'
price = float(price)
print(type(price))

# the str() function ==> convertig a anything to string
age = 26
age = str(age)
print(type(age))

price = 45.37
price = str(price)
print(type(price))

# Case Transformation Methods
# Methods are functions that belong to a specific class or object. It is not a standalone function
# And they are called using dot follow by the method
# sytax: object.method(argument)

# lower() ==> this is a string methond used to tranform/convert to lowercase
name = "PYTHON"
print(name.lower())

full_name = "Sherif Salumba"
print(full_name.lower())

# upper() ==> converts everything to uppercase
name = "Hamed"
print(name.upper())

program = "python programming"
print(program.upper())

# capitalize() ==> it converts the first charater
message = "hello world"
print(message.capitalize())

# title() ==> it helps to capitalize every first character of each word
print(message.title())

title = "the basics of python programming language"
print(title.title())

# swapcase() ==> for swapping lowercase to uppercase and verse versa
name = "pyTHon"
print(name.swapcase())
name = "Python"
print(name.swapcase())


# String Cleaning using Methods
# String cleaning is very important in programming b/c it helps us to easily clean
# textual data/information 

# strip() ==> It is used to remove spaces from both sides of a string

name = " John Smith "
print(name)
print(name.strip())
name = " John Smith"
print(name.strip())
name = "John Smith   "
print(name.strip())

# lstrip() ==> to remove spaces from the left side
name = "   John Smith "
print(name.lstrip())

# rstrip() ==> to remove spaces from the right side
name = " John Smith "
print(name.rstrip())

# How to remove a specific character
# To remove a charcater using the strip() that character has to be provided as 
# an argument within the method

message = "***Python**"
print(message)
print(message.strip("*"))

text = "***##Python##***"
print(text.strip("*").strip("#"))

# replace() ==> This replaces text or character with another
message = "We love coding in Java"
print(message)
print(message.replace("Java", "Python"))

name = "John Smith"  # John_Smith
print(name.replace(" ", "_"))

# +1-675-7008-567 ===> +16757008567
number = "+1-675-7008-567"
print(number.replace("-", ""))

# Transformation of strings into collections
# split() ==> it transform a string into a collection.
message = "We are learning Python Programming"
print(message.split())

word = "python"
print(word.split())

message = "We,are,good"
print(message.split(","))

# Transformation of a collection into a string
# join()  ==> this is just opposite of split()
message = ['We', 'are', 'learning', 'Python', 'Programming']
print(type(message))
string_message = " ".join(message)
print(string_message)

list_word = ["Python", "is", "amazing"] # Python is amazing
print(" ".join(list_word))


# Using strip(), split() and join() together
name = "John    Smith  "   # return John Smith
clean_name = name.strip().split()
clean_name = " ".join(clean_name)
print(clean_name)

# Find Text in a string
# find()  ==> use to find te index of a word/text or character in a string
message = "we loving coding in python programming"
print(message.find("python"))
print(message.find("in "))
print(message.find("xyz")) # this returns -1 if the text is not found

# index() ==> similar to find() but will raise an error if the text/character is not found
message = "we loving coding in python programming"
print(message.index("python"))
print(message.index("in "))
#print(message.index("xyz"))

# Counting of string characters
# count() ==> use to count a character in a string
message = "we loving coding in python programming"
print(message.count('p'))
print(message.count('o'))
print(message.count('in'))