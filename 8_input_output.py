"""
PYTHON BASICS: INPUT AND OUTPUT
This file contains code examples for input/output concepts.
"""

# ============================================================================
# PRINT FUNCTION - BASIC USAGE
# ============================================================================

print("Hello, World!")

print("This is a string")
print(42)
print(3.14)


# ============================================================================
# PRINT MULTIPLE ARGUMENTS
# ============================================================================

print("a", "b", "c")        # "a b c"
print(1, 2, 3, 4, 5)        # "1 2 3 4 5"


# ============================================================================
# PRINT WITH SEPARATOR
# ============================================================================

print("a", "b", "c", sep="-")      # "a-b-c"
print("a", "b", "c", sep="")       # "abc"
print("a", "b", "c", sep=" | ")    # "a | b | c"


# ============================================================================
# PRINT WITH END PARAMETER
# ============================================================================

print("No newline", end="")
print(" - continues on same line")

print("Line 1", end=" ")
print("Line 2", end=" ")
print("Line 3")


# ============================================================================
# PRINT FORMATTING
# ============================================================================

name = "John"
age = 25
price = 19.99

# Using f-strings
print(f"Name: {name}, Age: {age}")
print(f"Price: ${price:.2f}")

# Using format
print("Name: {}, Age: {}".format(name, age))

# Using % operator
print("Name: %s, Age: %d" % (name, age))


# ============================================================================
# PRINT WITH VARIABLES
# ============================================================================

var1 = "Hello"
var2 = 42
var3 = 3.14

print(var1)
print(var2)
print(var3)
print(var1, var2, var3)


# ============================================================================
# PRINT NEWLINES
# ============================================================================

print("Line 1")
print("Line 2")
print("Line 3")

print()  # Blank line

print("Line 4")


# ============================================================================
# INPUT FUNCTION
# ============================================================================

# Uncomment to test with user input
# name = input("Enter your name: ")
# print(f"Hello, {name}!")


# ============================================================================
# INPUT WITH CONVERSION
# ============================================================================

# Uncomment to test
# age_str = input("Enter your age: ")
# age = int(age_str)
# print(f"You are {age} years old")

# Short form
# age = int(input("Enter your age: "))
# print(f"You are {age} years old")


# ============================================================================
# INPUT WITH FLOAT CONVERSION
# ============================================================================

# Uncomment to test
# price_str = input("Enter price: $")
# price = float(price_str)
# print(f"Total with tax: ${price * 1.1:.2f}")


# ============================================================================
# MULTIPLE INPUTS
# ============================================================================

# Uncomment to test
# first_name = input("First name: ")
# last_name = input("Last name: ")
# age = int(input("Age: "))
# print(f"{first_name} {last_name} is {age} years old")


# ============================================================================
# INPUT WITH VALIDATION EXAMPLE
# ============================================================================

# Uncomment to test
# while True:
#     try:
#         age = int(input("Enter your age (number): "))
#         if 0 < age < 120:
#             print(f"Valid age: {age}")
#             break
#         else:
#             print("Age should be between 1 and 120")
#     except ValueError:
#         print("Please enter a valid number")


# ============================================================================
# STRIP WHITESPACE FROM INPUT
# ============================================================================

# Uncomment to test
# name = input("Enter your name: ").strip()
# print(f"Name: {name}")


# ============================================================================
# INPUT SPLITTING
# ============================================================================

# Uncomment to test with: "John 25 New York"
# data = input("Enter name, age, city (space-separated): ").split()
# if len(data) == 3:
#     name, age, city = data
#     print(f"Name: {name}, Age: {age}, City: {city}")
# else:
#     print("Invalid input")


# ============================================================================
# PRINTING DIFFERENT DATA TYPES
# ============================================================================

# Lists
numbers = [1, 2, 3, 4, 5]
print(numbers)

# Dictionaries
person = {"name": "John", "age": 25}
print(person)

# Tuples
coordinates = (10, 20)
print(coordinates)

# Boolean
is_active = True
print(is_active)

# None
empty = None
print(empty)


# ============================================================================
# PRINT FOR DEBUGGING
# ============================================================================

x = 10
y = 20
result = x + y

print(f"DEBUG: x={x}, y={y}, result={result}")


# ============================================================================
# UNPACKING IN PRINT
# ============================================================================

numbers = [1, 2, 3, 4, 5]
print(*numbers)  # "1 2 3 4 5"

print(*numbers, sep=", ")  # "1, 2, 3, 4, 5"


# ============================================================================
# PRINTING SPECIAL CHARACTERS
# ============================================================================

print("Line 1\nLine 2\nLine 3")      # Newlines
print("Column1\tColumn2\tColumn3")   # Tabs
print("Path: C:\\Users\\Name")        # Backslash
print('He said "Hello"')              # Quotes


# ============================================================================
# PRETTY PRINTING
# ============================================================================

import json
import pprint

data = {"name": "John", "age": 25, "hobbies": ["reading", "coding", "gaming"]}

# Using pprint for nice formatting
pprint.pprint(data)

# Using json for nice formatting
print(json.dumps(data, indent=2))


# ============================================================================
# PRINT TO FILE (Not stdout)
# ============================================================================

# Write to file
with open("output.txt", "w") as f:
    print("This goes to file", file=f)
    print("Second line", file=f)

# Note: Uncomment above if you want to create output.txt


# ============================================================================
# INTERACTIVE CALCULATOR EXAMPLE
# ============================================================================

# Uncomment to test
# print("=== Simple Calculator ===")
# try:
#     num1 = float(input("Enter first number: "))
#     operator = input("Enter operator (+, -, *, /): ")
#     num2 = float(input("Enter second number: "))
#     
#     if operator == "+":
#         result = num1 + num2
#     elif operator == "-":
#         result = num1 - num2
#     elif operator == "*":
#         result = num1 * num2
#     elif operator == "/":
#         if num2 != 0:
#             result = num1 / num2
#         else:
#             print("Error: Division by zero!")
#             result = None
#     else:
#         print("Invalid operator")
#         result = None
#     
#     if result is not None:
#         print(f"Result: {num1} {operator} {num2} = {result}")
# except ValueError:
#     print("Invalid input!")
