# math module is a built-in library in python. It helps us to access a collection
# of mathematical functions and constants

# import or call the math library
import math

# using the math module to print values of some constants
print(math.pi)
print(math.e) # returns Euler's number 2.718..
print(math.tau)

# use to perform rounding and some number manipulations
var = 63.627637
print(math.ceil(var))  # round up to the nearest integer
print(math.floor(var))  # round down to the nearest integer
print(math.trunc(var))  # cut off the decimal portion
print(math.factorial(5))  # finds the factorial of 5: 5! = 5x4x3x2x1.

# use to perform indices/powers and logarithmic function
print(math.sqrt(2))  # returns the square root of 2
print(math.sqrt(35627))
print(math.pow(2, 3))  # this 2 raise to power 3 = 8
print(math.log(100, 10)) # log of 100 to base 10
print(math.log(3, 2))
print(math.log(2, math.e))


print("**************************")
# Angular and trigonometric functions
# converting degrees to radian
print(math.radians(180))
print(math.radians(360))
print(math.radians(90))
print(math.radians(120))

# converting from radians to degrees
print(math.degrees(math.pi))
print(math.degrees(math.tau))
print(math.degrees(2.735627))

# use to calculate T=the Euclidean distance between two points
point1 = (2, 8)
point2 = (-3, 4)
print(math.dist(point1, point2))