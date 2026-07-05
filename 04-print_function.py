# Print function in Python PL helps to display an output either in for text or numbers etc
# E.x print Hi there, I'm learning Python Programming Language


#print("Hi there, I'm learning Python Programming Language\n")
#print('Hi there, I\'m learning Python Programming Language\n')

# print ; The High Level Language That I am learning is "Python"

#print('The High Level Language That I am learning is "Python"\n')
#print("The High Level Language That I am learning is \"Python\"\n")  
#print("Hello, y'all")

# Escape Characters : they allow us to include unprintable actions or symbols in our code
# Examples
# \n ===> Newline (moves the cursor to the next line)
# \t ===> (horizontal tab) (This inserts a tab space)
#print("TheBoyIsAGreatGuy")
#print("The\tBoy\tIs\tA\tGreat\tGuy")

# Print This output:
#Name: Hamed
#Age:  10

# Solution
#print("Name:\tHamed")
#print("Age:\t10")
#print("Name:\tHamed\nAge:\t10")

# \\ (Literal Backslash) ==> (a backslash is our code wil give error but to shield it from python
# to see that as an error we will add another blackslash in front it)

# print this file path: C:\Users\tijan\OneDrive\Documents\DevOpsWorkspaces\Tech_Environment_Setup\README.md
#print("C:\\Users\\tijan\\OneDrive\\Documents\\DevOpsWorkspaces\\Tech_Environment_Setup\\README.md")

# \' and \" (Escaped Quotes) (These allow us to use quotes inside a string that is already wrapped with the same quotes)
#print('Hey, I\'m good!')
#print("Python is \"COOL\"")

# \b (Backspace) ==> (Moves the cursor back by one space "deleting" the character before it)

#print("Helloo\b")

# \r (Carriage Return) (Moves the cursor back to the beginning of the next line)
#print("hello world\rPython")



# print function [print()] prints out an argument you provide in the parenthesis...
# If nothing is provided as an argument it prints an empty space. 
print("We are good learnong Python")      # prints an empty space in a new line.



# some keywords for formating our print function arguments
# sep ==> separator 
# end ==> to dictate where the print function ends 
# file ==> for our file output destination
# flush ==> for forcing immediate output


# By default python uses an empty space as a separator [sep=' ']
#print("He", "is", "Fine", sep="-")
#print('Hey', 'are', 'good', sep='-')

# for date formatting
#print("4", "26", "2026",  sep="-")
#print("4", "26", "2026",  sep="/")


month = "4"
day = "26"
year = "2026"
print(month, day, year, sep="/")

# The end keyword argument
# by default python will end your print statement with a new line.. That is it uses [end="\n"]

print("Hello, world!", end=" ")
print("Are you feeling good?")


# File print keyword is direct where we want our print output to be...
# Or it just helps to redirect an output to a file or stream instead of the default console
# By default python uses [sys.stdout] ==> print directly on your console

with open("log.txt", "w") as f:
    print("This is the log file.", file=f)
    print("Hello, world!", end=" ", file=f)
    print("Are you feeling good?", file=f) 



# Flush print function keyword ==> This is used as a buffer control. We wanna use to control the timing of our output
# Flush is usually a Boolean value... 
# By default it is set to False (means output is buffered for efficiency
# When set to True it forces the output to be written immediately to the screen/console 

import time
print("Processing...", end="", flush=True)
time.sleep(10)
print("Complete!")


