"""
PYTHON BASICS: STRINGS
This file contains code examples for strings concepts.
"""

# ============================================================================
# STRING INDEXING
# ============================================================================

text = "Hello, Python!"
print(text[0])          # 'H' (first character)
print(text[-1])         # '!' (last character)
print(text[1])          # 'e' (second character)
print(text[-2])         # 'n' (second to last)


# ============================================================================
# STRING SLICING
# ============================================================================

text = "Hello, Python!"
print(text[0:5])        # "Hello" (indices 0-4)
print(text[7:])         # "Python!" (from index 7 to end)
print(text[:5])         # "Hello" (from start to index 4)
print(text[::2])        # "Hlo yhn" (every 2nd character)
print(text[::-1])       # "!nohtyP ,olleH" (reversed)
print(text[6:12])       # "Python" (substring)


# ============================================================================
# STRING LENGTH
# ============================================================================

print(len("Hello"))     # 5
print(len(""))          # 0


# ============================================================================
# STRING METHODS - CASE
# ============================================================================

text = "Hello, Python!"
print(text.upper())     # "HELLO, PYTHON!"
print(text.lower())     # "hello, python!"
print(text.capitalize()) # "Hello, python!" (only first char uppercase)
print(text.title())     # "Hello, Python!" (first char of each word)


# ============================================================================
# STRING METHODS - WHITESPACE
# ============================================================================

text = "  Hello, World!  "
print(f"'{text.strip()}'")       # "'Hello, World!'" (remove both ends)
print(f"'{text.lstrip()}'")      # "'Hello, World!  '" (remove left)
print(f"'{text.rstrip()}'")      # "'  Hello, World!'" (remove right)


# ============================================================================
# STRING METHODS - SPLIT AND JOIN
# ============================================================================

text = "apple,banana,orange"
fruits = text.split(",")
print(fruits)  # ['apple', 'banana', 'orange']

# Joining
joined = "-".join(fruits)
print(joined)  # "apple-banana-orange"

# Split with whitespace (default)
sentence = "Hello world from Python"
words = sentence.split()
print(words)  # ['Hello', 'world', 'from', 'Python']


# ============================================================================
# STRING METHODS - REPLACE
# ============================================================================

text = "Hello, World!"
new_text = text.replace("World", "Python")
print(new_text)  # "Hello, Python!"

# Replace limited occurrences
text = "aaa"
result = text.replace("a", "b", 2)  # Replace only first 2
print(result)  # "bba"


# ============================================================================
# STRING METHODS - FIND AND INDEX
# ============================================================================

text = "Hello, World!"
print(text.find("World"))       # 7 (position of "World")
print(text.find("xyz"))         # -1 (not found)

# Using index (raises error if not found)
print(text.index("World"))      # 7
# print(text.index("xyz"))      # ValueError: substring not found


# ============================================================================
# STRING METHODS - STARTSWITH AND ENDSWITH
# ============================================================================

text = "Hello, Python!"
print(text.startswith("Hello"))    # True
print(text.startswith("world"))    # False
print(text.endswith("!"))          # True
print(text.endswith("Python!"))    # True


# ============================================================================
# STRING METHODS - COUNT
# ============================================================================

text = "apple apple banana apple"
print(text.count("apple"))  # 3
print(text.count("a"))      # 5


# ============================================================================
# STRING METHODS - CHECKING CONTENT
# ============================================================================

print("123".isdigit())          # True
print("abc".isalpha())          # True
print("abc123".isalnum())       # True
print("   ".isspace())          # True
print("Hello".islower())        # False
print("hello".islower())        # True
print("HELLO".isupper())        # True


# ============================================================================
# STRING FORMATTING - F-STRINGS (PYTHON 3.6+)
# ============================================================================

name = "John"
age = 25
city = "New York"

# Basic f-string
print(f"Name: {name}, Age: {age}")

# Expressions in f-string
print(f"Next year {name} will be {age + 1}")

# Format specifiers
price = 19.99
print(f"Price: ${price:.2f}")  # Fixed 2 decimals

# Padding
print(f"Name: {name:10}")    # Right-aligned, 10 chars
print(f"Name: {name:<10}")   # Left-aligned
print(f"Name: {name:^10}")   # Center-aligned


# ============================================================================
# STRING FORMATTING - FORMAT METHOD
# ============================================================================

name = "John"
age = 25

print("Name: {}, Age: {}".format(name, age))
print("Name: {0}, Age: {1}".format(name, age))
print("Name: {name}, Age: {age}".format(name=name, age=age))


# ============================================================================
# STRING FORMATTING - % OPERATOR (LEGACY)
# ============================================================================

name = "John"
age = 25
print("Name: %s, Age: %d" % (name, age))


# ============================================================================
# STRING METHODS - PARTITION
# ============================================================================

text = "Hello, World!"
before, sep, after = text.partition(", ")
print(f"Before: {before}, Sep: {sep}, After: {after}")
# Before: Hello, Sep: , , After: World!


# ============================================================================
# STRING METHODS - STRIP VARIATIONS
# ============================================================================

text = "xxxHelloxxx"
print(text.strip("x"))      # "Hello"
print(text.lstrip("x"))     # "Helloxxx"
print(text.rstrip("x"))     # "xxxHello"


# ============================================================================
# STRING METHODS - TRANSLATE AND MAKETRANS
# ============================================================================

text = "hello"
translation = str.maketrans("aeiou", "12345")
result = text.translate(translation)
print(result)  # "h1ll4"


# ============================================================================
# STRING CONCATENATION AND REPETITION
# ============================================================================

s1 = "Hello"
s2 = "World"

# Concatenation
result = s1 + " " + s2
print(result)  # "Hello World"

# Repetition
repeated = "Ha" * 3
print(repeated)  # "HaHaHa"

# Checking membership
print("H" in "Hello")      # True
print("x" in "Hello")      # False


# ============================================================================
# STRING ESCAPING
# ============================================================================

# Escape characters
print("Hello\nWorld")           # Newline
print("Hello\tWorld")           # Tab
print("Hello\\World")           # Backslash
print("He said \"Hello\"")      # Double quotes

# Raw string (ignore escapes)
print(r"Hello\nWorld")          # "Hello\nWorld" (not a newline)


# ============================================================================
# MULTILINE STRINGS
# ============================================================================

multiline = """This is a
multiline string
with multiple lines"""
print(multiline)

# Triple quotes for docstrings
text = '''
    Line 1
    Line 2
    Line 3
'''
print(text)


# ============================================================================
# STRING CASE-INSENSITIVE OPERATIONS
# ============================================================================

text = "Hello"
search = "hello"

print(text.lower() == search.lower())      # True
print(text.lower().find(search))           # 0
