# Memebership and Identity operators
# membership ==> checks if a value or element belogs to a collection
# Identity ==> checks the memory locations of variables
# membership operator = [in] or [not in]
# identity operator = [is] or [is not]

# membership examples in a list

colors = ["red", "blue", "green"]
print("blues" in colors)   # false
print("blue" in colors)   # True
print("green" in colors)    # True
print("blues" not in colors)  # True
print("blue" not in colors)   # false

# membership ex in a turple

US_State = ("CA", "NY", "TX", "PE")
print("NY" in US_State)   # true
print("NY" not in US_State)  # false
print("IL" in US_State)  # false
print("IL" not in US_State)  # true

# membership ex in a set
foods = {"noodles", "rice", "pizza", "beans"}
print("yam" in foods)
print("bread" in foods) 
print("bread" not in foods) 
print("pizza" in foods) 


# membership ex in a string
my_string = "Python is fun!"
print("fun" in my_string)
print("JAVA" in my_string)
print("Python" in my_string)
print("Python" not in my_string)

# membership ex in dictionary
student = {
    "name": "Abdul Muheez",
    "age": 13,
    "grade": "B"
}
print("age" in student)
print(13 in student)


# Identity operator ex
x = [2, 3, 5, 7]
y = [2, 3, 5, 7]

print(x is y)
print(y is not x)  # check for memory id
print(x == y) # compares values


x = 10
y = 10

print(">>>>>>>>>>>>>>")
print(x is y)
print(y is not x)  # check for memory id
print(x == y) # compares values