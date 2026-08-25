# Password validation
# check if password length >= 12
# check if password has Uppercase letter
# check if password has Lowercase letter
# # check if password has special characters
# check if password has number

password_length = True
uppercase_present = True
lowercase_present = True
special_character = True
number_present = True

validation = (password_length and uppercase_present and 
lowercase_present and special_character and number_present)

validation2 = all([password_length, uppercase_present, 
lowercase_present, special_character, number_present])

print(validation)
print(validation2)
