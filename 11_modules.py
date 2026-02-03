"""
PYTHON BASICS: MODULES AND LIBRARIES
This file contains code examples for modules and libraries concepts.
"""

# ============================================================================
# IMPORTING ENTIRE MODULE
# ============================================================================

import math

print(math.sqrt(16))    # 4.0
print(math.pi)          # 3.14159...
print(math.ceil(3.2))   # 4
print(math.floor(3.9))  # 3


# ============================================================================
# IMPORTING SPECIFIC FUNCTION
# ============================================================================

from math import sqrt, pi

print(sqrt(25))  # 5.0
print(pi)        # 3.14159...


# ============================================================================
# IMPORTING WITH ALIAS
# ============================================================================

from math import sqrt as square_root
result = square_root(36)
print(result)  # 6.0


# ============================================================================
# IMPORTING MODULE WITH ALIAS
# ============================================================================

import math as m
print(m.sqrt(49))  # 7.0


# ============================================================================
# IMPORTING ALL (NOT RECOMMENDED)
# ============================================================================

# Avoid: from math import *


# ============================================================================
# COMMON BUILT-IN MODULES - MATH
# ============================================================================

import math

# Trigonometric functions
print(math.sin(math.pi / 2))      # 1.0
print(math.cos(0))                # 1.0

# Logarithmic
print(math.log(10))               # 2.302...
print(math.log10(100))            # 2.0

# Other useful functions
print(math.factorial(5))          # 120
print(math.gcd(48, 18))           # 6


# ============================================================================
# COMMON BUILT-IN MODULES - RANDOM
# ============================================================================

import random

# Random integers
print(random.randint(1, 10))      # Random number 1-10

# Random float
print(random.random())            # Random float 0.0-1.0

# Random choice from list
colors = ["red", "green", "blue"]
print(random.choice(colors))

# Shuffle list
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)

# Set seed for reproducibility
random.seed(42)
print(random.randint(1, 10))


# ============================================================================
# COMMON BUILT-IN MODULES - DATETIME
# ============================================================================

from datetime import datetime, timedelta, date

# Current date and time
now = datetime.now()
print(f"Now: {now}")

# Current date only
today = date.today()
print(f"Today: {today}")

# Creating specific date
specific_date = datetime(2023, 12, 25, 15, 30, 0)
print(f"Specific: {specific_date}")

# Date arithmetic
tomorrow = today + timedelta(days=1)
next_week = today + timedelta(weeks=1)
print(f"Tomorrow: {tomorrow}")
print(f"Next week: {next_week}")

# Date formatting
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print(f"Formatted: {formatted}")


# ============================================================================
# COMMON BUILT-IN MODULES - OS
# ============================================================================

import os

# Get current working directory
cwd = os.getcwd()
print(f"Current directory: {cwd}")

# List files in directory
# files = os.listdir(".")
# print(f"Files: {files}")

# Check if path exists
# print(os.path.exists("test.txt"))

# Get file info
# print(os.path.getsize("test.txt"))

# Join paths (cross-platform)
path = os.path.join("folder", "subfolder", "file.txt")
print(f"Path: {path}")


# ============================================================================
# COMMON BUILT-IN MODULES - SYS
# ============================================================================

import sys

# Python version
print(f"Python version: {sys.version}")

# Command line arguments
# print(f"Arguments: {sys.argv}")

# Module search paths
# print(f"Path: {sys.path}")

# Exit the program
# sys.exit(0)  # Exit with code 0 (success)


# ============================================================================
# COMMON BUILT-IN MODULES - JSON
# ============================================================================

import json

# Dictionary to JSON string
data = {"name": "John", "age": 25, "city": "New York"}
json_string = json.dumps(data)
print(json_string)

# JSON string to dictionary
parsed = json.loads(json_string)
print(parsed)

# Pretty printing
pretty = json.dumps(data, indent=2)
print(pretty)

# Save to file
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

# Load from file
with open("data.json", "r") as f:
    loaded_data = json.load(f)
    print(loaded_data)


# ============================================================================
# COMMON BUILT-IN MODULES - RE (REGULAR EXPRESSIONS)
# ============================================================================

import re

# Simple pattern matching
text = "Hello 123 World"
pattern = r"\d+"
match = re.search(pattern, text)
if match:
    print(f"Found: {match.group()}")  # 123

# Find all matches
text = "Numbers: 123, 456, 789"
numbers = re.findall(r"\d+", text)
print(f"All numbers: {numbers}")  # ['123', '456', '789']

# Replace patterns
text = "Hello World"
new_text = re.sub(r"World", "Python", text)
print(new_text)  # Hello Python

# Pattern validation
email = "john@example.com"
pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
if re.match(pattern, email):
    print("Valid email")


# ============================================================================
# COMMON BUILT-IN MODULES - COLLECTIONS
# ============================================================================

from collections import Counter, defaultdict, OrderedDict

# Counter - count elements
words = ["apple", "banana", "apple", "cherry", "apple"]
counter = Counter(words)
print(counter)  # Counter({'apple': 3, 'banana': 1, 'cherry': 1})
print(counter.most_common(2))  # [('apple', 3), ('banana', 1)]

# defaultdict - default values for missing keys
dd = defaultdict(int)
dd["apple"] += 1
dd["apple"] += 1
print(dict(dd))  # {'apple': 2}


# ============================================================================
# COMMON BUILT-IN MODULES - ITERTOOLS
# ============================================================================

from itertools import combinations, permutations, chain

# Combinations
items = [1, 2, 3]
combos = list(combinations(items, 2))
print(f"Combinations: {combos}")  # [(1, 2), (1, 3), (2, 3)]

# Permutations
perms = list(permutations(items, 2))
print(f"Permutations: {perms}")  # [(1, 2), (1, 3), (2, 1), ...]

# Chain - combine iterables
list1 = [1, 2, 3]
list2 = [4, 5, 6]
chained = list(chain(list1, list2))
print(f"Chained: {chained}")  # [1, 2, 3, 4, 5, 6]


# ============================================================================
# IMPORTING FROM PACKAGE STRUCTURE
# ============================================================================

# Assuming package structure:
# mypackage/
#   __init__.py
#   module1.py
#   subpackage/
#     __init__.py
#     module2.py

# Importing from package
# from mypackage import module1
# from mypackage.subpackage import module2


# ============================================================================
# CHECKING IF MODULE AVAILABLE
# ============================================================================

def try_import(module_name):
    try:
        __import__(module_name)
        print(f"{module_name} is available")
    except ImportError:
        print(f"{module_name} is NOT available")

try_import("math")
try_import("numpy")
try_import("unknown_module")


# ============================================================================
# LISTING AVAILABLE MODULES
# ============================================================================

import sys

# Get list of all imported modules
# print(sys.modules.keys())

# Get list of built-in modules
print("Some built-in modules:")
print(dir())  # Lists current namespace


# ============================================================================
# MODULE RELOAD
# ============================================================================

# Force reload of a module (useful during development)
import importlib
import math

# Reload math module
# importlib.reload(math)


# ============================================================================
# CREATING SIMPLE MODULE EXAMPLE
# ============================================================================

# Create math_utils.py with:
# def add(a, b):
#     return a + b
# 
# def multiply(a, b):
#     return a * b
# 
# CONSTANT = 3.14

# Then import and use:
# import math_utils
# print(math_utils.add(5, 3))        # 8
# print(math_utils.multiply(5, 3))   # 15
# print(math_utils.CONSTANT)         # 3.14

# Or:
# from math_utils import add, multiply
# print(add(5, 3))
