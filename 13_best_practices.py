"""
PYTHON BASICS: BEST PRACTICES
This file contains code examples for Python best practices.
"""

# ============================================================================
# BEST PRACTICE 1: MEANINGFUL VARIABLE NAMES
# ============================================================================

# GOOD
user_age = 25
total_price = 99.99
is_active = True

# BAD - Avoid!
# a = 25
# tp = 99.99
# ia = True


# ============================================================================
# BEST PRACTICE 2: KEEP FUNCTIONS SMALL AND FOCUSED
# ============================================================================

# GOOD - Single responsibility
def calculate_total(items):
    """Calculate total price of items"""
    return sum(item["price"] * item["quantity"] for item in items)

def apply_tax(amount, tax_rate=0.1):
    """Apply tax to amount"""
    return amount * (1 + tax_rate)

def format_currency(amount):
    """Format amount as currency"""
    return f"${amount:.2f}"

# Usage
items = [
    {"price": 10.00, "quantity": 2},
    {"price": 5.00, "quantity": 3}
]
total = calculate_total(items)
with_tax = apply_tax(total)
formatted = format_currency(with_tax)
print(formatted)


# ============================================================================
# BEST PRACTICE 3: USE DOCSTRINGS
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
        
    Example:
        >>> calculate_average([10, 20, 30])
        20.0
    """
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    
    return sum(numbers) / len(numbers)

# Access docstring
print(calculate_average.__doc__)


# ============================================================================
# BEST PRACTICE 4: USE LIST COMPREHENSIONS
# ============================================================================

# GOOD - Pythonic and efficient
squares = [x**2 for x in range(10)]
evens = [x for x in range(10) if x % 2 == 0]

# LESS PYTHONIC
squares_loop = []
for x in range(10):
    squares_loop.append(x**2)


# ============================================================================
# BEST PRACTICE 5: FOLLOW PEP 8 NAMING CONVENTIONS
# ============================================================================

# Functions and variables: snake_case
def calculate_total_price():
    pass

user_name = "John"
total_items = 5

# Classes: PascalCase
class Person:
    pass

class UserAccount:
    pass

# Constants: UPPER_CASE
MAX_LOGIN_ATTEMPTS = 3
DEFAULT_TIMEOUT = 30


# ============================================================================
# BEST PRACTICE 6: HANDLE EXCEPTIONS PROPERLY
# ============================================================================

# GOOD - Catch specific exceptions
def read_config(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Config file {filename} not found")
        return None
    except PermissionError:
        print(f"Permission denied reading {filename}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

# BAD - Too broad
# try:
#     read_config("config.txt")
# except:
#     pass


# ============================================================================
# BEST PRACTICE 7: USE CONTEXT MANAGERS
# ============================================================================

# GOOD - Automatic resource cleanup
with open("data.txt", "r") as f:
    content = f.read()

# BAD - Manual management
# f = open("data.txt", "r")
# content = f.read()
# f.close()


# ============================================================================
# BEST PRACTICE 8: USE TYPE HINTS
# ============================================================================

def add_numbers(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

def process_users(users: list) -> dict:
    """Process list of users"""
    return {user["id"]: user["name"] for user in users}

def greet(name: str, age: int = 30) -> str:
    """Greet a person"""
    return f"Hello {name}, you are {age} years old"


# ============================================================================
# BEST PRACTICE 9: DRY - DON'T REPEAT YOURSELF
# ============================================================================

# GOOD - Reusable function
def apply_discount(price, discount_percent):
    """Apply discount to price"""
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be 0-100")
    return price * (1 - discount_percent / 100)

# Usage
item1_price = apply_discount(100, 10)
item2_price = apply_discount(50, 20)

# BAD - Repeated code
# item1_price = 100 * (1 - 10 / 100)
# item2_price = 50 * (1 - 20 / 100)


# ============================================================================
# BEST PRACTICE 10: USE GUARD CLAUSES
# ============================================================================

# GOOD - Early returns
def process_payment(amount, account):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    
    if not account.is_active:
        raise ValueError("Account not active")
    
    if amount > account.balance:
        raise ValueError("Insufficient funds")
    
    account.balance -= amount
    return True

# BAD - Nested conditions
# def process_payment(amount, account):
#     if amount > 0:
#         if account.is_active:
#             if amount <= account.balance:
#                 account.balance -= amount
#                 return True
#     return False


# ============================================================================
# BEST PRACTICE 11: USE DEFAULT ARGUMENTS PROPERLY
# ============================================================================

# GOOD - Immutable defaults
def create_list(name, items=None):
    if items is None:
        items = []
    return {"name": name, "items": items}

list1 = create_list("List 1")
list1["items"].append("item1")

list2 = create_list("List 2")  # Independent list
print(list2["items"])  # [] (not ['item1'])

# BAD - Mutable default (DANGER!)
# def bad_create_list(name, items=[]):
#     items.append("item")
#     return {"name": name, "items": items}


# ============================================================================
# BEST PRACTICE 12: VALIDATE INPUT
# ============================================================================

def calculate_percentage(value, total):
    """Calculate percentage"""
    if not isinstance(value, (int, float)):
        raise TypeError("value must be numeric")
    
    if not isinstance(total, (int, float)):
        raise TypeError("total must be numeric")
    
    if total == 0:
        raise ValueError("total cannot be zero")
    
    if value < 0 or total < 0:
        raise ValueError("values must be non-negative")
    
    return (value / total) * 100

print(calculate_percentage(25, 100))


# ============================================================================
# BEST PRACTICE 13: USE ASSERTIONS FOR DEBUGGING
# ============================================================================

def calculate_discount_percentage(price, discount):
    assert price > 0, "Price must be positive"
    assert 0 <= discount <= price, "Discount invalid"
    assert discount > 0, "Discount must be positive"
    
    return (discount / price) * 100


# ============================================================================
# BEST PRACTICE 14: WRITE TESTABLE CODE
# ============================================================================

# Separate I/O from logic
def calculate_statistics(numbers):
    """Pure function - easy to test"""
    if not numbers:
        raise ValueError("List cannot be empty")
    
    return {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers)
    }

# I/O wrapper
def process_file(filename):
    try:
        with open(filename, "r") as f:
            numbers = [int(line) for line in f]
        stats = calculate_statistics(numbers)
        return stats
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None


# ============================================================================
# BEST PRACTICE 15: USE MEANINGFUL COMMENTS
# ============================================================================

# BAD - Obvious comments
# x = 5  # Set x to 5
# y = x + 1  # Add 1 to x

# GOOD - Explain WHY not WHAT
# Calculate user discount based on purchase history
# Using exponential formula to reward loyal customers
discount_multiplier = 1 + (purchase_count * 0.01)


# ============================================================================
# BEST PRACTICE 16: AVOID MAGIC NUMBERS
# ============================================================================

# BAD
def is_adult(age):
    return age >= 18  # What does 18 mean?

# GOOD
LEGAL_VOTING_AGE = 18
def is_adult(age):
    return age >= LEGAL_VOTING_AGE


# ============================================================================
# BEST PRACTICE 17: USE ITERATORS EFFICIENTLY
# ============================================================================

# GOOD - Generator expression (memory efficient)
def large_dataset():
    for i in range(1000000):
        yield i

# Process without loading everything into memory
result = sum(x**2 for x in large_dataset() if x % 2 == 0)

# BAD - Loads everything into memory
# result = sum([x**2 for x in range(1000000) if x % 2 == 0])


# ============================================================================
# BEST PRACTICE 18: USE MEANINGFUL CONSTANTS
# ============================================================================

# Configuration constants
DATABASE_URL = "postgresql://localhost/mydb"
MAX_RETRIES = 3
REQUEST_TIMEOUT = 30  # seconds
DEBUG_MODE = False

# Status codes
STATUS_SUCCESS = 200
STATUS_ERROR = 500


# ============================================================================
# BEST PRACTICE 19: GROUP IMPORTS
# ============================================================================

# Standard library
import os
import sys
from datetime import datetime
from collections import defaultdict

# Third-party
# import numpy as np
# import requests

# Local imports
# from mymodule import myfunction


# ============================================================================
# BEST PRACTICE 20: WRITE MAINTAINABLE CODE
# ============================================================================

class BankAccount:
    """Represents a bank account with basic operations"""
    
    def __init__(self, account_number, initial_balance=0):
        """Initialize account"""
        self.account_number = account_number
        self._balance = initial_balance
        self._transactions = []
    
    def deposit(self, amount):
        """Add money to account"""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        
        self._balance += amount
        self._transactions.append({"type": "deposit", "amount": amount})
    
    def withdraw(self, amount):
        """Withdraw money from account"""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        
        self._balance -= amount
        self._transactions.append({"type": "withdrawal", "amount": amount})
    
    def get_balance(self):
        """Get current balance"""
        return self._balance
    
    def get_transaction_history(self):
        """Get transaction history"""
        return self._transactions.copy()


# Usage
account = BankAccount("12345", 1000)
account.deposit(500)
account.withdraw(200)
print(f"Balance: {account.get_balance()}")
print(f"History: {account.get_transaction_history()}")
