"""
VARIABLES AND DATA TYPES
code examples for variables and data types concepts.
"""

# ============================================================================
# REFERENCE VS VALUE EXAMPLE
# ============================================================================

# Example of reference concept:
a = [1, 2, 3]
b = a              # b references same list as a, not a copy
b.append(4)        # Modifies the original list
print(a)           # [1, 2, 3, 4]


# ============================================================================
# BASIC VARIABLES
# ============================================================================

name = "John"           # String variable
age = 25                # Integer variable
height = 5.9            # Float variable
is_student = True       # Boolean variable


# ============================================================================
# MUTABILITY DIFFERENCE
# ============================================================================

# Immutable (string)
s = "hello"
s2 = s.upper()      # Creates NEW string, original unchanged
print(s)            # "hello" (unchanged)

# Mutable (list)
lst = [1, 2, 3]
lst.append(4)       # Modifies EXISTING list
print(lst)          # [1, 2, 3, 4]


# ============================================================================
# STRING EXAMPLES
# ============================================================================

message = "Hello, Python!"
print(message[0])       # 'H' (indexing starts at 0)
print(len(message))     # 13 (length)


# ============================================================================
# INTEGER EXAMPLES
# ============================================================================

num1 = 42
num2 = -100
num3 = 0
big_num = 123456789012345678901234567890  # Unlimited precision


# ============================================================================
# FLOAT EXAMPLES
# ============================================================================

price = 19.99
scientific = 1.5e-3     # 0.0015
print(0.1 + 0.2)        # 0.30000000000000004 (precision issue)


# ============================================================================
# BOOLEAN EXAMPLES
# ============================================================================

is_active = True
is_deleted = False
if is_active:           # This works because True is truthy
    print("Active")

if "":                  # False (empty string is falsy)
    print("This won't print")
    
if "hello":             # True (non-empty string is truthy)
    print("This will print")


# ============================================================================
# NONE TYPE
# ============================================================================

# None represents absence of value or "nothing"
result = None
print(result)           # None
print(type(result))     # <class 'NoneType'>

# Functions without explicit return return None
def no_return():
    print("This function doesn't return anything")

return_val = no_return()    # None
print(return_val)           # None

# Checking for None
value = None
if value is None:
    print("Value is None")

# Using None as default value
def greet(name=None):
    if name is None:
        print("Hello, stranger!")
    else:
        print(f"Hello, {name}!")

greet()              # Hello, stranger!
greet("Alice")       # Hello, Alice!

# None is falsy in boolean context
if None:
    print("This won't print (None is falsy)")

# None as placeholder
data = {
    "name": "John",
    "email": None,      # Not provided yet
    "phone": None
}


# ============================================================================
# LIST EXAMPLES
# ============================================================================

fruits = ["apple", "banana", "orange"]
mixed = [1, "hello", 3.14, True]
print(fruits[0])              # "apple"
print(fruits[-1])             # "orange" (negative indexing from end)


# ============================================================================
# TUPLE EXAMPLES
# ============================================================================

coordinates = (10, 20)
single_item = (5,)     # Note: comma needed for single item
x, y = coordinates     # Tuple unpacking
print(x)               # 10
print(y)               # 20

# Using tuple as dictionary key
location_map = {(0, 0): "origin", (1, 1): "diagonal"}


# ============================================================================
# DICTIONARY EXAMPLES
# ============================================================================

person = {"name": "John", "age": 25, "city": "New York"}
print(person["name"])         # "John"
person["age"] = 26     # Modifying value

# Keys must be immutable
good_dict = {(1, 2): "valid", "key": "value"}  # Tuples as keys work
# bad_dict = {[1, 2]: "invalid"}  # Lists as keys will error


# ============================================================================
# SET EXAMPLES
# ============================================================================

colors = {"red", "blue", "green"}
colors.add("yellow")
colors.remove("red")

# Set operations
set_a = {1, 2, 3}
set_b = {2, 3, 4}
print(set_a | set_b)   # {1, 2, 3, 4} (union)
print(set_a & set_b)   # {2, 3} (intersection)
print(set_a - set_b)   # {1} (difference)


# ============================================================================
# FROZENSET EXAMPLES
# ============================================================================

# Frozenset is an immutable version of set
# Cannot be modified after creation
fs = frozenset([1, 2, 3, 4, 5])
print(fs)               # frozenset({1, 2, 3, 4, 5})
print(type(fs))         # <class 'frozenset'>

# Convert set to frozenset
regular_set = {1, 2, 3}
frozen = frozenset(regular_set)
print(frozen)           # frozenset({1, 2, 3})

# Immutability - cannot add or remove items
# fs.add(6)             # AttributeError: 'frozenset' object has no attribute 'add'
# fs.remove(1)          # AttributeError: 'frozenset' object has no attribute 'remove'

# Frozensets are hashable - can be used as dictionary keys
location_sets = {
    frozenset([0, 0]): "origin",
    frozenset([1, 1]): "diagonal"
}
print(location_sets)    # {frozenset({0}): 'origin', frozenset({1}): 'diagonal'}

# Frozensets can be used in regular sets (unlike mutable sets)
set_of_sets = {frozenset([1, 2]), frozenset([3, 4]), frozenset([1, 2])}
print(set_of_sets)      # {frozenset({1, 2}), frozenset({3, 4})}

# Set operations work on frozensets
fs1 = frozenset([1, 2, 3])
fs2 = frozenset([2, 3, 4])
print(fs1 | fs2)        # frozenset({1, 2, 3, 4}) (union)
print(fs1 & fs2)        # frozenset({2, 3}) (intersection)
print(fs1 - fs2)        # frozenset({1}) (difference)
print(fs1 ^ fs2)        # frozenset({1, 4}) (symmetric difference)

# Checking membership in frozenset
print(2 in fs1)         # True
print(5 in fs1)         # False

# Frozenset is immutable and hashable
my_dict = {}
my_dict[fs1] = "immutable set"
print(my_dict)          # {frozenset({1, 2, 3}): 'immutable set'}
