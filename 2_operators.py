"""
OPERATORS
 code examples for operators concepts.
"""

# ============================================================================
# ARITHMETIC OPERATORS
# ============================================================================

# Basic arithmetic operations
print("\n--- Arithmetic Operations ---")
print(f"5 + 3 = {5 + 3}")        # 8
print(f"5 - 3 = {5 - 3}")        # 2
print(f"5 * 3 = {5 * 3}")        # 15
print(f"5 / 3 = {5 / 3}")        # 1.666...
print(f"5 // 3 = {5 // 3}")      # 1
print(f"5 % 3 = {5 % 3}")        # 2
print(f"2 ** 3 = {2 ** 3}")      # 8
print(f"-5 = {-5}")              # -5 (unary minus)
print(f"+5 = {+5}")              # 5 (unary plus)

# Arithmetic with variables
x = 10
y = 3
print(f"\n{x} + {y} = {x + y}")
print(f"{x} * {y} = {x * y}")
print(f"{x} ** {y} = {x ** y}")


# ============================================================================
# COMPARISON OPERATORS 
# ============================================================================

# Equality (==) vs Identity (is)
print("\n--- Comparison Operators ---")
a = [1, 2, 3]
b = [1, 2, 3]
print(f"a == b: {a == b}")        # True (same values)
print(f"a is b: {a is b}")        # False (different objects in memory)

c = a
print(f"a is c: {a is c}")        # True (same object, same reference)
print(f"a == c: {a == c}")        # True (same values)

# Other comparison operators
print(f"\n5 == 5: {5 == 5}")      # True
print(f"5 != 3: {5 != 3}")        # True
print(f"5 > 3: {5 > 3}")          # True
print(f"5 < 3: {5 < 3}")          # False
print(f"5 >= 5: {5 >= 5}")        # True
print(f"3 <= 5: {3 <= 5}")        # True


# ============================================================================
# LOGICAL OPERATORS
# ============================================================================

age = 25
print((age > 18) and (age < 65))   # True
print((age < 18) or (age > 65))    # False
print(not (age == 25))             # False

# Short-circuit evaluation examples
print("\n--- Short-Circuit Evaluation ---")
x = 0
print(f"0 and (1/0): {x and (1/x)}")            # 0 (right side never evaluated - no division by zero!)
print(f"0 or 'default': {x or 'default'}")     # "default" (uses default value)

# Practical short-circuit use
def expensive_operation():
    print("This function was called!")
    return True

print("\nFalse and expensive_operation(): ", end="")
result = False and expensive_operation()       # Function not called
print(result)

print("True or expensive_operation(): ", end="")
result = True or expensive_operation()         # Function not called
print(result)


# ============================================================================
# OPERATOR PRECEDENCE EXAMPLES
# ============================================================================

# Exponentiation has higher precedence than multiplication
result1 = 2 + 3 * 4        # 14 (multiplication first)
result2 = 2 ** 3 * 4       # 32 (exponentiation first: 8 * 4)
result3 = -3 ** 2          # -9 (exponentiation before negation)

# Chained comparisons
x = 5
print(1 < x < 10)          # True (equivalent to (1 < x) and (x < 10))


# ============================================================================
# DIVISION OPERATORS
# ============================================================================

print(5 / 2)              # 2.5 (true division - returns float)
print(5 // 2)             # 2 (floor division - returns integer)
print(-7 // 2)            # -4 (floor division rounds DOWN for negative)
print(5 % 2)              # 1 (modulus - remainder)

# Using modulus for practical checks
n = 10
if n % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# ============================================================================
# ASSIGNMENT OPERATORS
# ============================================================================

x = 5
print(f"Initial x: {x}")

x += 3      # x = x + 3
print(f"After x += 3: {x}")     # 8

x -= 2      # x = x - 2
print(f"After x -= 2: {x}")     # 6

x *= 2      # x = x * 2
print(f"After x *= 2: {x}")     # 12

x /= 3      # x = x / 3
print(f"After x /= 3: {x}")     # 4.0


# ============================================================================
# COMPOUND COMPARISONS
# ============================================================================

# Check if value is in range
score = 85
if 70 <= score < 100:
    print("Passing grade")

# Multiple conditions
age = 30
income = 50000
if age > 18 and income > 40000:
    print("Eligible for loan")


# ============================================================================
# LOGICAL OPERATORS WITH REAL RETURN VALUES
# ============================================================================

# 'and' returns first falsy value or last value
result_and1 = 5 and 10           # 10 (both truthy, returns last)
result_and2 = 0 and 10           # 0 (first is falsy, returns it)
print(f"5 and 10 = {result_and1}")
print(f"0 and 10 = {result_and2}")

# 'or' returns first truthy value or last value
result_or1 = 0 or 5              # 5 (first falsy, returns second)
result_or2 = 10 or 5             # 10 (first truthy, returns it)
print(f"0 or 5 = {result_or1}")
print(f"10 or 5 = {result_or2}")

# Practical use case: default values
name = "" or "Unknown"
print(f"Name: {name}")           # "Unknown"


# ============================================================================
# MEMBERSHIP OPERATORS
# ============================================================================

print("\n--- Membership Operators (in, not in) ---")

# Lists
fruits = ["apple", "banana", "orange"]
print(f"'apple' in fruits: {'apple' in fruits}")           # True
print(f"'grape' in fruits: {'grape' in fruits}")           # False
print(f"'grape' not in fruits: {'grape' not in fruits}")   # True

# Strings
text = "Hello World"
print(f"\n'Hello' in text: {'Hello' in text}")       # True
print(f"'hello' in text: {'hello' in text}")         # False (case-sensitive)
print(f"'World' not in text: {'World' not in text}") # False

# Dictionaries (checks keys, not values)
user = {"name": "John", "age": 30, "email": "john@example.com"}
print(f"\n'name' in user: {'name' in user}")         # True (key exists)
print(f"'John' in user: {'John' in user}")           # False (value, not key)
print(f"'age' not in user: {'age' not in user}")     # False

# Practical use: validation
allowed_colors = ["red", "green", "blue"]
user_color = "red"
if user_color in allowed_colors:
    print(f"\n{user_color} is allowed")
else:
    print(f"\n{user_color} is not allowed")

# Checking if item not in collection
blocked_words = ["spam", "abuse", "hate"]
comment = "nice post"
if comment.lower() not in blocked_words:
    print("Comment approved")
