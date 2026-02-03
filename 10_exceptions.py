"""
PYTHON BASICS: EXCEPTION HANDLING
This file contains code examples for exception handling concepts.
"""

# ============================================================================
# BASIC TRY-EXCEPT
# ============================================================================

try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")


# ============================================================================
# MULTIPLE EXCEPTION TYPES
# ============================================================================

try:
    num = int(input("Enter a number: "))
    result = 10 / num
except ValueError:
    print("Invalid input! Please enter a number.")
except ZeroDivisionError:
    print("Cannot divide by zero!")


# ============================================================================
# CATCHING MULTIPLE EXCEPTIONS IN ONE BLOCK
# ============================================================================

try:
    num = int(input("Enter a number: "))
    result = 10 / num
except (ValueError, ZeroDivisionError) as e:
    print(f"Error occurred: {e}")


# ============================================================================
# EXCEPTION OBJECT AND TRACEBACK
# ============================================================================

try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    print(f"Error args: {e.args}")


# ============================================================================
# TRY-EXCEPT-ELSE
# ============================================================================

try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Invalid input!")
else:
    print(f"You entered: {num}")
    print("Conversion was successful!")


# ============================================================================
# TRY-EXCEPT-FINALLY
# ============================================================================

try:
    file = open("test.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found!")
finally:
    if 'file' in locals() and not file.closed:
        file.close()
    print("Cleanup completed")


# ============================================================================
# TRY-EXCEPT-ELSE-FINALLY
# ============================================================================

try:
    num = 10
    result = num / 2
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    print(f"Division successful: {result}")
finally:
    print("Operation completed")


# ============================================================================
# RAISING EXCEPTIONS
# ============================================================================

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 120:
        raise ValueError("Age cannot be more than 120!")
    return True

try:
    validate_age(-5)
except ValueError as e:
    print(f"Validation error: {e}")


# ============================================================================
# CUSTOM EXCEPTION CLASSES
# ============================================================================

class InsufficientFundsError(Exception):
    """Custom exception for insufficient funds"""
    pass

class Account:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient funds!")
        self.balance -= amount
        return self.balance

# Usage
account = Account(100)
try:
    account.withdraw(150)
except InsufficientFundsError as e:
    print(f"Transaction failed: {e}")


# ============================================================================
# EXCEPTION HIERARCHY
# ============================================================================

# Specific exceptions first, general last
try:
    data = {"name": "John"}
    print(data["age"])
except KeyError:
    print("Key not found!")
except (KeyError, ValueError):
    print("Data error!")
except Exception:
    print("General error!")


# ============================================================================
# COMMON EXCEPTIONS
# ============================================================================

# ValueError - invalid value
try:
    int("abc")
except ValueError:
    print("ValueError: Cannot convert 'abc' to integer")

# IndexError - list index out of range
try:
    lst = [1, 2, 3]
    print(lst[10])
except IndexError:
    print("IndexError: List index out of range")

# KeyError - dictionary key not found
try:
    dct = {"a": 1}
    print(dct["b"])
except KeyError:
    print("KeyError: Key not found")

# AttributeError - object has no attribute
try:
    text = "hello"
    print(text.unknown_method())
except AttributeError:
    print("AttributeError: Attribute not found")

# TypeError - wrong type
try:
    result = "hello" + 5
except TypeError:
    print("TypeError: Cannot concatenate string and integer")


# ============================================================================
# EXCEPTION CHAINING
# ============================================================================

try:
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        raise ValueError("Invalid operation") from e
except ValueError as e:
    print(f"Error: {e}")
    print(f"Cause: {e.__cause__}")


# ============================================================================
# FINALLY FOR RESOURCE CLEANUP
# ============================================================================

class DatabaseConnection:
    def __init__(self):
        self.connected = False
    
    def connect(self):
        print("Connecting to database...")
        self.connected = True
    
    def disconnect(self):
        print("Disconnecting from database...")
        self.connected = False
    
    def query(self):
        if not self.connected:
            raise RuntimeError("Not connected!")
        return "Result"

# Always disconnect, even if error occurs
db = DatabaseConnection()
try:
    db.connect()
    result = db.query()
    print(result)
finally:
    db.disconnect()


# ============================================================================
# CONTEXT MANAGERS FOR AUTOMATIC CLEANUP
# ============================================================================

# File operations use context manager
with open("test.txt", "w") as file:
    file.write("Hello, World!")
# File automatically closes here


# ============================================================================
# CUSTOM CONTEXT MANAGER
# ============================================================================

class MyContextManager:
    def __enter__(self):
        print("Entering context")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting context")
        return False  # Don't suppress exceptions

# Usage
with MyContextManager() as m:
    print("Inside context")
# Automatically calls __exit__


# ============================================================================
# EXCEPTION FILTERING
# ============================================================================

def divide_numbers(num1, num2):
    """Divide with error handling"""
    try:
        return num1 / num2
    except TypeError:
        print("Error: Both arguments must be numbers")
        return None
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

print(divide_numbers(10, 2))   # 5.0
print(divide_numbers(10, 0))   # None
print(divide_numbers("10", 2)) # None


# ============================================================================
# RETRY PATTERN WITH EXCEPTIONS
# ============================================================================

import random

def unreliable_operation():
    """Simulates an operation that fails randomly"""
    if random.random() < 0.7:
        raise RuntimeError("Operation failed!")
    return "Success"

def retry(func, max_attempts=3, delay=1):
    """Retry a function multiple times"""
    import time
    
    for attempt in range(1, max_attempts + 1):
        try:
            return func()
        except RuntimeError as e:
            if attempt == max_attempts:
                raise
            print(f"Attempt {attempt} failed. Retrying...")
            time.sleep(delay)

# Uncomment to test
# try:
#     result = retry(unreliable_operation)
#     print(f"Result: {result}")
# except RuntimeError:
#     print("All attempts failed!")


# ============================================================================
# ASSERT FOR DEBUGGING
# ============================================================================

def calculate_discount(price, discount_percent):
    assert price > 0, "Price must be positive"
    assert 0 <= discount_percent <= 100, "Discount must be between 0 and 100"
    return price * (1 - discount_percent / 100)

# This works
print(calculate_discount(100, 10))  # 90.0

# This raises AssertionError
try:
    print(calculate_discount(-100, 10))
except AssertionError as e:
    print(f"Assertion failed: {e}")
