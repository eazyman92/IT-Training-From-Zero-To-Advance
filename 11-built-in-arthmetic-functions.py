# Built-in Arithmetic functions
# 1. abs()  ==> returns the absolute value of a number
print(abs(-100))

x = abs(-32)
print(x)

y = abs(30 - 50)
print(y)

print(abs(567))


# 2. round()  ==> use to round decimal numbers to a desire dp
# round(value, dp)
print(round(3.674))  # to 0 dp
print(round(3.674, 1))  # to 1 dp
print(round(3.674, 2))  # to 2 dp

# 3. pow()  ==> it performs exponentiation
# pow(base, exponent)
print(pow(2, 3))  # 2 ** 3
print(pow(23, 7))
print(pow(2, -1))
print(pow(4, -2))
print(pow(-3, 2))

# min() ==> this is the minimum function and it return the lowest value number a dataset
print("**************************")
list = [3, 7, 10, 42, 2, 109]
print(min(list))

# max() ==> maximum function and it returns the largest value of a number in a dataset
print(max(list))

# sum() ==> this is the sum function and it returns the total of all numbers in a dataset
print(sum(list))

# len() ==> use to calculate the total numbers contained in a list
print(len(list))

average = sum(list) / len(list)
print(average)
