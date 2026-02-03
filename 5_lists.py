"""
PYTHON BASICS: LISTS
This file contains code examples for lists concepts.
"""

# ============================================================================
# LIST CREATION AND ACCESS
# ============================================================================

my_list = [1, 2, 3, 4, 5]
print(my_list[0])       # 1 (first element)
print(my_list[-1])      # 5 (last element)
print(my_list[1:3])     # [2, 3] (slicing - creates new list)

# Negative indexing
print(my_list[-2])      # 4 (second from last)


# ============================================================================
# LIST SLICING
# ============================================================================

# Basic slicing: list[start:end:step]
numbers = list(range(10))  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print("Original:", numbers)
print("First 3:", numbers[:3])        # [0, 1, 2]
print("From index 5:", numbers[5:])   # [5, 6, 7, 8, 9]
print("Middle:", numbers[3:7])        # [3, 4, 5, 6]
print("Every 2nd:", numbers[::2])     # [0, 2, 4, 6, 8]
print("Reversed:", numbers[::-1])     # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
print("Last 3:", numbers[-3:])        # [7, 8, 9]


# ============================================================================
# LIST METHODS - APPEND
# ============================================================================

fruits = ["apple", "banana"]
fruits.append("orange")
print(fruits)  # ["apple", "banana", "orange"]


# ============================================================================
# LIST METHODS - INSERT
# ============================================================================

fruits = ["apple", "banana"]
fruits.insert(1, "mango")
print(fruits)  # ["apple", "mango", "banana"]


# ============================================================================
# LIST METHODS - REMOVE AND POP
# ============================================================================

fruits = ["apple", "mango", "banana", "orange"]
fruits.remove("mango")
print(fruits)  # ["apple", "banana", "orange"]

# Pop returns and removes the item
last_item = fruits.pop()  # Removes last item
print(f"Popped: {last_item}")  # "orange"
print(f"Remaining: {fruits}")  # ["apple", "banana"]

# Pop with index
first_item = fruits.pop(0)
print(f"Popped first: {first_item}")  # "apple"


# ============================================================================
# LIST METHODS - SORT AND REVERSE
# ============================================================================

numbers = [3, 1, 4, 1, 5, 9, 2, 6]
numbers_copy = numbers.copy()

numbers.sort()
print(f"Sorted: {numbers}")  # [1, 1, 2, 3, 4, 5, 6, 9]

numbers_copy.sort(reverse=True)
print(f"Sorted reverse: {numbers_copy}")  # [9, 6, 5, 4, 3, 2, 1, 1]


# ============================================================================
# LIST METHODS - REVERSE
# ============================================================================

letters = ["a", "b", "c", "d"]
letters.reverse()
print(letters)  # ["d", "c", "b", "a"]


# ============================================================================
# LIST METHODS - COUNT AND INDEX
# ============================================================================

numbers = [1, 2, 3, 2, 4, 2, 5]
count = numbers.count(2)
print(f"Count of 2: {count}")  # 3

index = numbers.index(4)
print(f"Index of 4: {index}")  # 4


# ============================================================================
# LIST METHODS - CLEAR
# ============================================================================

items = [1, 2, 3, 4, 5]
items.clear()
print(items)  # []


# ============================================================================
# LIST COMPREHENSION - BASIC
# ============================================================================

squares = [x**2 for x in range(5)]
print(f"Squares: {squares}")  # [0, 1, 4, 9, 16]

# Double each number
doubled = [x * 2 for x in range(5)]
print(f"Doubled: {doubled}")  # [0, 2, 4, 6, 8]


# ============================================================================
# LIST COMPREHENSION - WITH CONDITION
# ============================================================================

evens = [x for x in range(10) if x % 2 == 0]
print(f"Even numbers: {evens}")  # [0, 2, 4, 6, 8]

# Only positive after operation
values = [x - 5 for x in range(10) if x > 5]
print(f"Positive after x-5: {values}")  # [1, 2, 3, 4]


# ============================================================================
# LIST COMPREHENSION - NESTED
# ============================================================================

matrix = [[i*j for j in range(3)] for i in range(3)]
print("Matrix:")
for row in matrix:
    print(row)
# [[0, 0, 0], [0, 1, 2], [0, 2, 4]]


# ============================================================================
# LIST COMPREHENSION - NESTED ITERATION
# ============================================================================

# Flatten nested list
nested = [[1, 2, 3], [4, 5], [6, 7, 8]]
flat = [item for sublist in nested for item in sublist]
print(f"Flattened: {flat}")  # [1, 2, 3, 4, 5, 6, 7, 8]


# ============================================================================
# COPYING LISTS
# ============================================================================

original = [1, 2, 3]

# Shallow copy - different objects
copy1 = original.copy()
copy1.append(4)
print(f"Original: {original}")  # [1, 2, 3]
print(f"Copy: {copy1}")          # [1, 2, 3, 4]

# Reference - same object
copy2 = original
copy2.append(5)
print(f"Original after copy2: {original}")  # [1, 2, 3, 5]


# ============================================================================
# LIST UNPACKING
# ============================================================================

numbers = [1, 2, 3]
a, b, c = numbers
print(f"a: {a}, b: {b}, c: {c}")

# Extended unpacking
first, *middle, last = [1, 2, 3, 4, 5]
print(f"First: {first}, Middle: {middle}, Last: {last}")


# ============================================================================
# LIST OPERATIONS
# ============================================================================

list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Concatenation
combined = list1 + list2
print(f"Combined: {combined}")  # [1, 2, 3, 4, 5, 6]

# Repetition
repeated = [1, 2] * 3
print(f"Repeated: {repeated}")  # [1, 2, 1, 2, 1, 2]

# Checking membership
print(2 in list1)      # True
print(5 in list1)      # False


# ============================================================================
# LIST ITERATION METHODS
# ============================================================================

# Using enumerate
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(f"{index}: {color}")

# Using zip
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# Using map
numbers = [1, 2, 3, 4]
doubled = list(map(lambda x: x * 2, numbers))
print(f"Doubled with map: {doubled}")

# Using filter
numbers = [1, 2, 3, 4, 5, 6]
evens_filtered = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens with filter: {evens_filtered}")


# ============================================================================
# DICTIONARY COMPREHENSION
# ============================================================================

# Create dictionary from list
numbers = [1, 2, 3, 4, 5]
squared_dict = {num: num**2 for num in numbers}
print(f"Squared dict: {squared_dict}")  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Dictionary comprehension with condition
even_squared = {num: num**2 for num in numbers if num % 2 == 0}
print(f"Even squared: {even_squared}")  # {2: 4, 4: 16}

# Inverting dictionary
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print(f"Inverted: {inverted}")  # {1: 'a', 2: 'b', 3: 'c'}

# Dictionary comprehension from two lists
keys = ["name", "age", "city"]
values = ["John", 25, "NYC"]
my_dict = {k: v for k, v in zip(keys, values)}
print(f"Zipped dict: {my_dict}")  # {'name': 'John', 'age': 25, 'city': 'NYC'}


# ============================================================================
# SET COMPREHENSION
# ============================================================================

# Create set from list
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique = {num for num in numbers}
print(f"Unique numbers: {unique}")  # {1, 2, 3, 4}

# Set comprehension with condition
even_numbers = {num for num in range(10) if num % 2 == 0}
print(f"Even numbers: {even_numbers}")  # {0, 2, 4, 6, 8}

# Extract unique lengths of strings
words = ["apple", "pie", "apple", "banana", "pie"]
lengths = {len(word) for word in words}
print(f"Unique lengths: {lengths}")  # {3, 6}
