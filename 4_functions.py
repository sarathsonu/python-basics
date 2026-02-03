"""
PYTHON BASICS: FUNCTIONS
This file contains code examples for functions concepts.
"""

# ============================================================================
# BASIC FUNCTION DEFINITION AND CALL
# ============================================================================

def greet(name):
    """Greeting function"""
    message = f"Hello, {name}!"
    return message

print(greet("John"))    # Output: Hello, John!


# ============================================================================
# FUNCTION WITH MULTIPLE PARAMETERS
# ============================================================================

def add(a, b):          # a, b are parameters
    return a + b

result = add(5, 3)      # 5, 3 are arguments
print(result)           # 8


# ============================================================================
# FUNCTION WITH DEFAULT PARAMETERS
# ============================================================================

def greet_default(name="User"):
    return f"Hello, {name}!"

print(greet_default())          # Hello, User!
print(greet_default("John"))    # Hello, John!


# ============================================================================
# FUNCTION RETURNING MULTIPLE VALUES
# ============================================================================

def get_coordinates():
    """Returns a tuple of coordinates"""
    return 10, 20

x, y = get_coordinates()
print(f"X: {x}, Y: {y}")


# ============================================================================
# FUNCTION WITH *ARGS (VARIABLE POSITIONAL ARGUMENTS)
# ============================================================================

def sum_numbers(*args):
    """Sum any number of arguments"""
    total = 0
    for num in args:
        total += num
    return total

print(sum_numbers(1, 2, 3, 4))  # 10
print(sum_numbers(5, 10, 15))   # 30


# ============================================================================
# FUNCTION WITH **KWARGS (VARIABLE KEYWORD ARGUMENTS)
# ============================================================================

def print_info(**kwargs):
    """Print any keyword arguments"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="John", age=25, city="New York")


# ============================================================================
# FUNCTION WITH MIXED ARGUMENTS
# ============================================================================

def mixed_args(a, b, *args, **kwargs):
    """Function with all types of arguments"""
    print(f"a: {a}, b: {b}")
    print(f"args: {args}")
    print(f"kwargs: {kwargs}")

mixed_args(1, 2, 3, 4, 5, name="John", age=25)


# ============================================================================
# FUNCTION WITH DOCSTRING
# ============================================================================

def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.
    
    Args:
        numbers: List of numeric values
        
    Returns:
        Float: The average of the numbers
        
    Raises:
        ValueError: If list is empty
    """
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    
    total = sum(numbers)
    count = len(numbers)
    return total / count

result = calculate_average([10, 20, 30])
print(f"Average: {result}")


# ============================================================================
# RECURSIVE FUNCTION
# ============================================================================

def factorial(n):
    """Calculate factorial recursively"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"5! = {factorial(5)}")  # 120


# ============================================================================
# FUNCTION WITH DEFAULT MUTABLE ARGUMENT (DANGEROUS!)
# ============================================================================

# BAD - Don't do this!
def bad_append_to_list(item, my_list=[]):
    """BAD: Using mutable default argument"""
    my_list.append(item)
    return my_list

# The list persists across calls!
print(bad_append_to_list(1))    # [1]
print(bad_append_to_list(2))    # [1, 2] - UNEXPECTED!


# ============================================================================
# FUNCTION WITH PROPER DEFAULT MUTABLE ARGUMENT
# ============================================================================

# GOOD - Correct way
def good_append_to_list(item, my_list=None):
    """GOOD: Properly handling mutable default arguments"""
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list

print(good_append_to_list(1))    # [1]
print(good_append_to_list(2))    # [2] - Correct!


# ============================================================================
# FUNCTION PARAMETER PASSING - IMMUTABLE
# ============================================================================

def modify_immutable(x):
    """Modifying immutable objects doesn't affect original"""
    x = x + 10
    return x

num = 5
result = modify_immutable(num)
print(f"Original num: {num}")    # 5 (unchanged)
print(f"Returned value: {result}")  # 15


# ============================================================================
# FUNCTION PARAMETER PASSING - MUTABLE
# ============================================================================

def modify_mutable(lst):
    """Modifying mutable objects affects original"""
    lst.append(4)

original_list = [1, 2, 3]
modify_mutable(original_list)
print(f"Original list: {original_list}")  # [1, 2, 3, 4] (MODIFIED!)


# ============================================================================
# LAMBDA FUNCTIONS (ANONYMOUS FUNCTIONS)
# ============================================================================

# Simple lambda
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# Lambda in sorting
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78}
]

sorted_by_score = sorted(students, key=lambda s: s["score"], reverse=True)
for student in sorted_by_score:
    print(f"{student['name']}: {student['score']}")


# ============================================================================
# FUNCTION WITH TYPE HINTS (PYTHON 3.5+)
# ============================================================================

def add_with_hints(a: int, b: int) -> int:
    """Add two numbers with type hints"""
    return a + b

print(f"5 + 3 = {add_with_hints(5, 3)}")


# ============================================================================
# FUNCTION SCOPE EXAMPLE
# ============================================================================

global_var = 10

def func_with_scope():
    local_var = 20          # Local to this function
    print(f"Local: {local_var}")
    print(f"Global: {global_var}")

func_with_scope()
print(f"Global outside: {global_var}")
# print(local_var)          # This would raise NameError


# ============================================================================
# USING GLOBAL AND NONLOCAL
# ============================================================================

counter = 0

def increment_global():
    global counter
    counter += 1
    return counter

print(increment_global())  # 1
print(increment_global())  # 2
print(counter)             # 2


# ============================================================================
# NESTED FUNCTION WITH NONLOCAL
# ============================================================================

def outer():
    count = 0
    
    def inner():
        nonlocal count
        count += 1
        return count
    
    print(inner())  # 1
    print(inner())  # 2
    return count

result = outer()
print(result)  # 2
