# Arithmetic Assignment Operators
# These are operators that help to update the value of a variable.
# Examples these operators are:
"""
1. (+=) ==> add and assign. Ex: x += 10  means x = x + 10: if x = 5, then x = 5 + 10 = 15

2. (-=) ==> subtract and assign. Ex. x -=3 means x = x - 3: if x = 10, then x = 10 -3 = 7

3. (*=) ==> multiple and assign. Ex. x *= 2 means x = x * 2: if x = 20, then x = 20 * 2 = 40

4 (/=)  ==> divide and assign. Ex. x /= 4 means x = x / 4: if x = 20, then x = 20 / 4 = 5.0

5. (//=) ==> floor divide and assign. Ex. x //= 3 means x = x // 3: if x = 10, then x = 10 // 3 = 3

6. (%=) ==> modulus and assign. Ex. x %= 2 means x = x % 2: if x is 5, then x = 5 % 2 = 1

7. (**=) ==> exponent and assign. Ex. x **= 3 means x = x ** 3: if x = 2, then x = 2 ** 3 = 8
"""

# Add and Assign
x = 5
x += 16  # x = 5 + 16
print(x)

# Subtract and Assign
y = 67
y -= 23
print(y)

# Multiply and assign
z = 3
z *= 42
print(z)

# divide and assign
total_score = 560
total_score /= 100  
print(total_score)

# floor divide and assign
whole_part = 341
whole_part //= 4   # whole_part = 341 // 4 = 85
print(whole_part)

# modulus and assign
mod = 60
mod %= 7
print(mod)

# exponent and assign
exp = 4
exp **= 3
print(exp)


