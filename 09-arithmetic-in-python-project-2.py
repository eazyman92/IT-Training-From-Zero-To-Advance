"""

This program will help us to calculate a user's interest on a funds saved over a period of time in years.
Our program will:-
1. accept inputs from the user {-amoount to be saved, -interest rate in %, -time in years (per annum)}
2. the main function of the program - which is to calc. the interest 
3. data type to use: amount ~> float, interest ~> float, time ~> float.
4. formula to use; interest = (amount * interest * time) / 100
5. Calc. total amount = amount + interest
6. final output: message given back to the user showing their total amount after a given period

"""
print()
print("***********************************")
print("This is your interest calculator!")
print("***********************************\n")

# accepting inputs from our users
user_name = input("What is your name? ")
amount = float(input("What is the amount in USD you are willing to save? "))
interest_rate = float(input("What is your interest rate in %? eg. 13, 14.6, 10.5...: "))
time = float(input("What is the period of time in years? "))

# calculating the interest
interest = (amount * interest_rate * time) /100

# calculating total amount
total_amount = amount + interest

# display the output 
print()
print(f"Hey {user_name}! Your total amount after {time} years @ {interest_rate}% rate is ${total_amount:,.2f}.")