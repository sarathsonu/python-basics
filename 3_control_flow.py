"""
 CONTROL FLOW
 code examples for control flow concepts.
"""

# ============================================================================
# CONDITIONAL STATEMENTS - IF/ELIF/ELSE
# ============================================================================

age = 20
if age < 13:
    print("Child")
elif age < 18:
    print("Teenager")
else:
    print("Adult")


# ============================================================================
# IF/ELIF/ELSE WITH MULTIPLE CONDITIONS
# ============================================================================

score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")


# ============================================================================
# TRUTHY/FALSY VALUES IN CONDITIONALS
# ============================================================================

# Falsy value check
if "":
    print("This won't print (empty string is falsy)")

# Truthy value check
if "hello":
    print("This will print (non-empty string is truthy)")

# Checking if list is empty
items = []
if not items:
    print("List is empty")

items = [1, 2, 3]
if items:
    print("List has items")


# ============================================================================
# FOR LOOP - ITERATING OVER SEQUENCES
# ============================================================================

# Basic for loop
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

print("---")

# Using range()
for i in range(5):      # 0, 1, 2, 3, 4
    print(i)

print("---")

# Loop with break and continue
for i in range(10):
    if i == 3:
        continue        # Skip this iteration
    if i == 7:
        break           # Exit the loop
    print(i)


# ============================================================================
# ENUMERATE - GET INDEX AND VALUE
# ============================================================================

fruits = ["apple", "banana", "orange"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")


# ============================================================================
# FOR LOOP WITH RANGE VARIATIONS
# ============================================================================

# range(start, stop, step)
print("Forward with step 1:")
for i in range(0, 6, 1):
    print(i, end=" ")
print()

print("Forward with step 2:")
for i in range(0, 10, 2):
    print(i, end=" ")
print()

print("Backward:")
for i in range(5, 0, -1):
    print(i, end=" ")
print()


# ============================================================================
# WHILE LOOP
# ============================================================================

count = 0
while count < 5:
    print(count)
    count += 1          # Increment counter


# ============================================================================
# WHILE LOOP WITH BREAK
# ============================================================================

count = 0
while True:
    print(count)
    count += 1
    if count >= 5:
        break


# ============================================================================
# WHILE LOOP - USER INPUT VALIDATION
# ============================================================================

# Uncomment to test with user input
# while True:
#     try:
#         age = int(input("Enter your age: "))
#         if age > 0:
#             print(f"Valid age: {age}")
#             break
#         else:
#             print("Age must be positive")
#     except ValueError:
#         print("Please enter a valid number")


# ============================================================================
# NESTED LOOPS
# ============================================================================

print("Multiplication table:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end="  ")
    print()  # New line after each row


# ============================================================================
# FOR LOOP WITH ELSE
# ============================================================================

# else executes when loop completes normally (not via break)
for i in range(5):
    if i == 10:
        print("Found 10")
        break
else:
    print("Loop completed normally (no break)")

print("---")

# else doesn't execute if break is used
for i in range(5):
    if i == 3:
        print("Found 3")
        break
else:
    print("This won't print")


# ============================================================================
# ITERATING OVER STRINGS
# ============================================================================

text = "hello"
for char in text:
    print(char)

print("---")

# Iterating with zip for parallel iteration
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old")


# ============================================================================
# LOOP CONTROL WITH CONTINUE
# ============================================================================

print("Skip even numbers:")
for i in range(10):
    if i % 2 == 0:
        continue        # Skip even numbers
    print(i)


# ============================================================================
# PASS STATEMENT - PLACEHOLDER (DOES NOTHING)
# ============================================================================

# pass is useful as a placeholder when you need a statement but don't have code yet
# Commonly used in empty functions, classes, or conditionals during development

def future_function():
    """This function will be implemented later"""
    pass  # Placeholder - prevents IndentationError

# Using pass in conditional
status = "pending"
if status == "pending":
    pass  # TODO: implement pending logic
elif status == "complete":
    print("Task is complete")

# Using pass in class definition
class PlaceholderClass:
    pass

# Creating instance
obj = PlaceholderClass()
print(f"Created object: {obj}")

# Using pass in exception handling
try:
    result = 10 / 2
except ZeroDivisionError:
    pass  # Ignore this error silently


# ============================================================================
# DEL STATEMENT - DELETING VARIABLES, LIST ITEMS, AND DICT KEYS
# ============================================================================

# Delete variable
x = 10
print(f"x = {x}")
del x
# print(x)  # NameError: x is not defined

# Delete list item by index
items = ["apple", "banana", "orange", "grape"]
del items[1]  # Remove "banana"
print(f"After del items[1]: {items}")  # ['apple', 'orange', 'grape']

# Delete multiple list items (using slicing)
numbers = [1, 2, 3, 4, 5, 6]
del numbers[1:4]  # Remove items at indices 1, 2, 3
print(f"After del numbers[1:4]: {numbers}")  # [1, 5, 6]

# Delete dictionary key
person = {"name": "John", "age": 25, "city": "NYC"}
del person["age"]
print(f"After del person['age']: {person}")  # {'name': 'John', 'city': 'NYC'}

# Delete entire list
my_list = [1, 2, 3]
del my_list
# print(my_list)  # NameError: my_list is not defined

# Alternative: Using pop() instead of del for safer removal
items = [10, 20, 30, 40]
removed = items.pop(1)  # Remove and return item at index 1
print(f"Popped value: {removed}, Remaining: {items}")  # Popped value: 20, Remaining: [10, 30, 40]

# Alternative: Using remove() for value-based removal
colors = ["red", "blue", "green", "blue"]
colors.remove("blue")  # Removes first occurrence
print(f"After remove: {colors}")  # ['red', 'green', 'blue']
