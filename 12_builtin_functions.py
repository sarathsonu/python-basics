"""
PYTHON BASICS: BUILT-IN FUNCTIONS
This file contains code examples for built-in functions concepts.
"""

# ============================================================================
# TYPE CHECKING FUNCTIONS
# ============================================================================

# type() - Get object type
print(type(42))              # <class 'int'>
print(type(3.14))            # <class 'float'>
print(type("hello"))         # <class 'str'>
print(type([1, 2, 3]))       # <class 'list'>
print(type({"a": 1}))        # <class 'dict'>
print(type(True))            # <class 'bool'>


# ============================================================================
# TYPE CONVERSION FUNCTIONS
# ============================================================================

# int() - Convert to integer
print(int(3.14))             # 3
print(int("42"))             # 42
print(int("101", 2))         # 5 (binary to decimal)

# float() - Convert to float
print(float(42))             # 42.0
print(float("3.14"))         # 3.14

# str() - Convert to string
print(str(42))               # "42"
print(str(3.14))             # "3.14"
print(str([1, 2, 3]))        # "[1, 2, 3]"

# bool() - Convert to boolean
print(bool(1))               # True
print(bool(0))               # False
print(bool(""))              # False
print(bool("hello"))         # True


# ============================================================================
# LENGTH FUNCTION
# ============================================================================

print(len([1, 2, 3, 4, 5]))        # 5
print(len("Hello"))                # 5
print(len({"a": 1, "b": 2}))       # 2
print(len((10, 20, 30)))           # 3


# ============================================================================
# MIN AND MAX FUNCTIONS
# ============================================================================

numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(min(numbers))          # 1
print(max(numbers))          # 9

print(min(5, 2, 8, 1))       # 1
print(max(5, 2, 8, 1))       # 8

# With key function
words = ["apple", "pie", "a"]
print(min(words))            # "a" (alphabetically)
print(max(words, key=len))   # "apple" (longest)


# ============================================================================
# SUM FUNCTION
# ============================================================================

numbers = [1, 2, 3, 4, 5]
print(sum(numbers))          # 15
print(sum([10, 20, 30]))     # 60

# Sum with start value
print(sum(numbers, 10))      # 25 (15 + 10)


# ============================================================================
# ABSOLUTE VALUE
# ============================================================================

print(abs(10))               # 10
print(abs(-10))              # 10
print(abs(3.14))             # 3.14
print(abs(-3.14))            # 3.14


# ============================================================================
# ROUND FUNCTION
# ============================================================================

print(round(3.14159))        # 3
print(round(3.14159, 2))     # 3.14
print(round(3.5))            # 4
print(round(2.5))            # 2 (banker's rounding)


# ============================================================================
# SORTED FUNCTION
# ============================================================================

numbers = [3, 1, 4, 1, 5, 9]
print(sorted(numbers))       # [1, 1, 3, 4, 5, 9]
print(sorted(numbers, reverse=True))  # [9, 5, 4, 3, 1, 1]

# Sort strings
words = ["banana", "apple", "cherry"]
print(sorted(words))         # ['apple', 'banana', 'cherry']

# Sort with key function
print(sorted(words, key=len))  # ['apple', 'banana', 'cherry'] (by length)

students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78}
]
sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
print(sorted_students)


# ============================================================================
# REVERSED FUNCTION
# ============================================================================

numbers = [1, 2, 3, 4, 5]
reversed_list = list(reversed(numbers))
print(reversed_list)         # [5, 4, 3, 2, 1]

# Reverse string
text = "Hello"
reversed_text = "".join(reversed(text))
print(reversed_text)         # "olleH"


# ============================================================================
# ENUMERATE FUNCTION
# ============================================================================

fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Starting index from 1
for index, fruit in enumerate(fruits, 1):
    print(f"{index}: {fruit}")


# ============================================================================
# ZIP FUNCTION
# ============================================================================

names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["New York", "London", "Paris"]

# Zip two lists
for name, age in zip(names, ages):
    print(f"{name}: {age}")

# Zip three lists
for name, age, city in zip(names, ages, cities):
    print(f"{name} ({age}) from {city}")

# Unzip
pairs = [("a", 1), ("b", 2), ("c", 3)]
letters, numbers = zip(*pairs)
print(f"Letters: {letters}")  # ('a', 'b', 'c')
print(f"Numbers: {numbers}")  # (1, 2, 3)


# ============================================================================
# ANY AND ALL FUNCTIONS
# ============================================================================

# any() - True if any element is True
print(any([False, False, True]))   # True
print(any([False, False, False]))  # False
print(any([]))                     # False

# all() - True if all elements are True
print(all([True, True, True]))     # True
print(all([True, False, True]))    # False
print(all([]))                     # True (vacuous truth)

# Practical uses
numbers = [2, 4, 6, 8, 10]
print(all(n % 2 == 0 for n in numbers))  # True (all even)

numbers = [2, 4, 5, 8]
print(any(n % 2 != 0 for n in numbers))  # True (has odd)


# ============================================================================
# MAP FUNCTION
# ============================================================================

# Map - apply function to each element
numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16]

# Map with multiple iterables
list1 = [1, 2, 3]
list2 = [4, 5, 6]
added = list(map(lambda x, y: x + y, list1, list2))
print(added)  # [5, 7, 9]


# ============================================================================
# FILTER FUNCTION
# ============================================================================

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6, 8, 10]

# Filter with None removes falsy values
numbers = [1, 0, 2, 0, 3, 0]
non_zero = list(filter(None, numbers))
print(non_zero)  # [1, 2, 3]


# ============================================================================
# REDUCE FUNCTION
# ============================================================================

from functools import reduce

numbers = [1, 2, 3, 4]
product = reduce(lambda x, y: x * y, numbers)
print(product)  # 24 (1*2*3*4)

# Sum using reduce
total = reduce(lambda x, y: x + y, numbers)
print(total)  # 10


# ============================================================================
# RANGE FUNCTION
# ============================================================================

# Basic range
print(list(range(5)))              # [0, 1, 2, 3, 4]
print(list(range(2, 5)))           # [2, 3, 4]
print(list(range(0, 10, 2)))       # [0, 2, 4, 6, 8]
print(list(range(10, 0, -1)))      # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]


# ============================================================================
# SLICE OBJECTS
# ============================================================================

numbers = list(range(10))
s = slice(2, 7, 2)
print(numbers[s])    # [2, 4, 6]

# Equivalent to
print(numbers[2:7:2])  # [2, 4, 6]


# ============================================================================
# ORD AND CHR FUNCTIONS
# ============================================================================

# ord() - Character to ASCII/Unicode code
print(ord('A'))       # 65
print(ord('a'))       # 97
print(ord('0'))       # 48

# chr() - ASCII/Unicode code to character
print(chr(65))        # 'A'
print(chr(97))        # 'a'
print(chr(48))        # '0'


# ============================================================================
# HASH FUNCTION
# ============================================================================

print(hash(42))              # Hash of integer
print(hash("hello"))         # Hash of string
print(hash((1, 2, 3)))       # Hash of tuple

# Strings with same value have same hash
print(hash("test") == hash("test"))  # True


# ============================================================================
# ID FUNCTION
# ============================================================================

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(id(a))         # Memory address of a
print(id(b))         # Same as id(a) - same object
print(id(c))         # Different - different object
print(id(a) == id(b))    # True
print(id(a) == id(c))    # False


# ============================================================================
# CALLABLE FUNCTION
# ============================================================================

def my_function():
    pass

print(callable(my_function))     # True
print(callable(print))            # True
print(callable(lambda x: x))     # True
print(callable(42))               # False
print(callable("string"))        # False


# ============================================================================
# ISINSTANCE AND ISSUBCLASS
# ============================================================================

print(isinstance(42, int))           # True
print(isinstance("hello", str))      # True
print(isinstance([1, 2], list))      # True

# Check multiple types
print(isinstance(42, (int, float)))  # True
print(isinstance("hello", (int, float)))  # False

# Inheritance
class Animal:
    pass

class Dog(Animal):
    pass

dog = Dog()
print(isinstance(dog, Dog))          # True
print(isinstance(dog, Animal))       # True
print(issubclass(Dog, Animal))       # True


# ============================================================================
# VARS AND DIR FUNCTIONS
# ============================================================================

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person("John", 25)
print(vars(person))  # {'name': 'John', 'age': 25}

# dir() - list attributes and methods
print(dir(person))


# ============================================================================
# HELP FUNCTION
# ============================================================================

# Get help on a function
# help(print)
# help(list.append)


# ============================================================================
# EVAL AND EXEC
# ============================================================================

# eval() - evaluate expression
result = eval("2 + 3 * 4")
print(result)  # 14

# Be careful with eval - security risk!
# eval("__import__('os').system('rm -rf /')")  # DANGER!

# exec() - execute code
code = """
x = 10
y = 20
print(f"x + y = {x + y}")
"""
exec(code)
