"""
PYTHON BASICS: DICTIONARIES
This file contains code examples for dictionaries concepts.
"""

# ============================================================================
# DICTIONARY CREATION AND ACCESS
# ============================================================================

person = {"name": "John", "age": 25, "city": "New York"}
print(person["name"])               # "John"
print(person.get("age"))            # 25
print(person.get("email", "N/A"))   # "N/A" (default value if key doesn't exist)

# Direct access with [] raises KeyError if key doesn't exist
# print(person["email"])            # KeyError!


# ============================================================================
# DICTIONARY METHODS - KEYS, VALUES, ITEMS
# ============================================================================

person = {"name": "John", "age": 25, "city": "New York"}

print("Keys:", person.keys())        # dict_keys(['name', 'age', 'city'])
print("Values:", person.values())    # dict_values(['John', 25, 'New York'])
print("Items:", person.items())      # dict_items([('name', 'John'), ...])


# ============================================================================
# DICTIONARY ITERATION
# ============================================================================

person = {"name": "John", "age": 25}

# Iterate over keys (default)
for key in person:
    print(key)

print("---")

# Iterate over key-value pairs
for key, value in person.items():
    print(f"{key}: {value}")


# ============================================================================
# DICTIONARY MODIFICATION - ADD AND UPDATE
# ============================================================================

person = {"name": "John", "age": 25}

# Add new key-value
person["email"] = "john@email.com"
print(person)

# Modify existing value
person["age"] = 26
print(person)


# ============================================================================
# DICTIONARY METHODS - DELETE
# ============================================================================

person = {"name": "John", "age": 25, "city": "New York"}

# Using del
del person["city"]
print(person)  # {'name': 'John', 'age': 25}

# Using pop
removed_value = person.pop("age")
print(f"Removed value: {removed_value}")  # 25
print(person)  # {'name': 'John'}

# Using pop with default
value = person.pop("age", "Not found")
print(f"Pop with default: {value}")  # "Not found"


# ============================================================================
# DICTIONARY METHODS - UPDATE
# ============================================================================

dict1 = {"a": 1, "b": 2}
dict2 = {"b": 20, "c": 30}

dict1.update(dict2)
print(dict1)  # {"a": 1, "b": 20, "c": 30}


# ============================================================================
# DICTIONARY UNPACKING (PYTHON 3.5+)
# ============================================================================

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

merged = {**dict1, **dict2}
print(merged)  # {"a": 1, "b": 2, "c": 3, "d": 4}

# Unpacking with override
merged2 = {**dict1, **{"b": 20, "e": 5}}
print(merged2)  # {"a": 1, "b": 20, "e": 5}


# ============================================================================
# DICTIONARY USING TUPLES AS KEYS
# ============================================================================

location_map = {(0, 0): "origin", (1, 1): "diagonal", (10, 20): "far"}

print(location_map[(0, 0)])      # "origin"
print(location_map[(1, 1)])      # "diagonal"

# Lists as keys don't work (not hashable)
# bad_dict = {[1, 2]: "invalid"}  # TypeError: unhashable type: 'list'


# ============================================================================
# DICTIONARY COMPREHENSION
# ============================================================================

# Basic dictionary comprehension
squares_dict = {x: x**2 for x in range(5)}
print(squares_dict)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# With condition
even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
print(even_squares)  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

# From two lists
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
person_dict = {name: age for name, age in zip(names, ages)}
print(person_dict)  # {"Alice": 25, "Bob": 30, "Charlie": 35}


# ============================================================================
# NESTED DICTIONARIES
# ============================================================================

company = {
    "employees": {
        "John": {"age": 30, "department": "IT"},
        "Alice": {"age": 28, "department": "HR"}
    },
    "name": "Tech Corp"
}

print(company["employees"]["John"]["age"])  # 30
print(company["name"])                       # "Tech Corp"


# ============================================================================
# DEFAULT DICTIONARY (defaultdict)
# ============================================================================

from collections import defaultdict

# Regular dict with get method
regular_dict = {}
count = regular_dict.get("apple", 0)
count += 1
regular_dict["apple"] = count

# Using defaultdict
counter = defaultdict(int)
counter["apple"] += 1
counter["apple"] += 1
counter["banana"] += 1
print(dict(counter))  # {'apple': 2, 'banana': 1}


# ============================================================================
# DICTIONARY METHODS - CLEAR AND COPY
# ============================================================================

original = {"a": 1, "b": 2}
copy_dict = original.copy()
copy_dict["c"] = 3

print(f"Original: {original}")  # {'a': 1, 'b': 2}
print(f"Copy: {copy_dict}")      # {'a': 1, 'b': 2, 'c': 3}


# ============================================================================
# CHECKING IF KEY EXISTS
# ============================================================================

person = {"name": "John", "age": 25}

if "name" in person:
    print("Name exists")

if "email" in person:
    print("Email exists")
else:
    print("Email doesn't exist")

if "email" not in person:
    print("Email not in dictionary")


# ============================================================================
# REAL-WORLD EXAMPLE - USER DATABASE
# ============================================================================

users = {
    "user1": {"name": "John", "age": 30, "email": "john@example.com"},
    "user2": {"name": "Alice", "age": 25, "email": "alice@example.com"},
    "user3": {"name": "Bob", "age": 35, "email": "bob@example.com"}
}

# Find user
username = "user2"
if username in users:
    user = users[username]
    print(f"Found: {user['name']}, Age: {user['age']}")

# List all users
print("\nAll users:")
for user_id, info in users.items():
    print(f"  {user_id}: {info['name']} ({info['age']})")

# Get average age
total_age = sum(user["age"] for user in users.values())
average_age = total_age / len(users)
print(f"\nAverage age: {average_age}")


# ============================================================================
# DICTIONARY SETDEFAULT
# ============================================================================

my_dict = {"a": 1}

# Get value, set default if not exists
value = my_dict.setdefault("a", 10)
print(f"a = {value}")  # 1 (already exists)

value = my_dict.setdefault("b", 20)
print(f"b = {value}")  # 20 (just added)
print(my_dict)  # {'a': 1, 'b': 20}
