"""
PYTHON BASICS: OBJECT-ORIENTED PROGRAMMING (OOP)
This file contains code examples for OOP concepts.
"""

# ============================================================================
# CLASS DEFINITION AND INSTANTIATION
# ============================================================================

class Person:
    """A class to represent a person"""
    
    def __init__(self, name, age):
        """Constructor - called when creating new instance"""
        self.name = name        # Instance variable
        self.age = age

# Creating instances (objects)
person1 = Person("John", 25)
person2 = Person("Alice", 30)

print(f"Person 1: {person1.name}, Age: {person1.age}")
print(f"Person 2: {person2.name}, Age: {person2.age}")


# ============================================================================
# INSTANCE VARIABLES AND METHODS
# ============================================================================

class Car:
    """A class to represent a car"""
    
    def __init__(self, brand, model, year):
        """Initialize car attributes"""
        self.brand = brand
        self.model = model
        self.year = year
        self.speed = 0
    
    def accelerate(self, increment):
        """Increase car speed"""
        self.speed += increment
        return f"{self.brand} {self.model} accelerated to {self.speed} km/h"
    
    def brake(self, decrement):
        """Decrease car speed"""
        self.speed = max(0, self.speed - decrement)
        return f"Braked. Current speed: {self.speed} km/h"
    
    def get_info(self):
        """Return car information"""
        return f"{self.year} {self.brand} {self.model}, Speed: {self.speed} km/h"

# Using instances
car1 = Car("Toyota", "Camry", 2022)
print(car1.get_info())
print(car1.accelerate(50))
print(car1.accelerate(30))
print(car1.brake(20))


# ============================================================================
# CLASS VARIABLES VS INSTANCE VARIABLES
# ============================================================================

class Dog:
    """A class to represent a dog"""
    
    # Class variable - shared by all instances
    species = "Canis familiaris"
    dog_count = 0
    
    def __init__(self, name, breed):
        """Instance variables - unique to each instance"""
        self.name = name
        self.breed = breed
        Dog.dog_count += 1  # Increment class variable
    
    @classmethod
    def get_dog_count(cls):
        """Return total number of dogs created"""
        return cls.dog_count

# Creating dogs
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "German Shepherd")
dog3 = Dog("Lucy", "Labrador")

print(f"Total dogs: {Dog.get_dog_count()}")
print(f"Dog 1: {dog1.name}, Breed: {dog1.breed}, Species: {dog1.species}")
print(f"Dog 2: {dog2.name}, Breed: {dog2.breed}, Species: {dog2.species}")


# ============================================================================
# INHERITANCE
# ============================================================================

class Animal:
    """Base class (parent class)"""
    
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound
    
    def make_sound(self):
        return f"{self.name} makes {self.sound}"
    
    def describe(self):
        return f"This is {self.name}"

class Cat(Animal):
    """Derived class (child class) - inherits from Animal"""
    
    def __init__(self, name, breed):
        super().__init__(name, "meow")  # Call parent constructor
        self.breed = breed
    
    def describe(self):  # Override parent method
        return f"{self.name} is a {self.breed} cat"

class Canine(Animal):
    """Another derived class - renamed from Dog to avoid conflict"""
    
    def __init__(self, name, breed):
        super().__init__(name, "woof")
        self.breed = breed
    
    def describe(self):
        return f"{self.name} is a {self.breed} dog"

# Using inheritance
cat = Cat("Whiskers", "Siamese")
dog = Canine("Rex", "Bulldog")

print(cat.make_sound())      # Inherited method
print(cat.describe())         # Overridden method

print(dog.make_sound())       # Inherited method
print(dog.describe())         # Overridden method


# ============================================================================
# POLYMORPHISM
# ============================================================================

# Polymorphism: Same method name, different behavior
def animal_sound(animal_obj):
    """Function that works with any animal"""
    print(animal_obj.make_sound())

# Works with different types
animals_list = [cat, dog, Cat("Tom", "Persian"), Canine("Buddy", "Poodle")]

for individual_animal in animals_list:
    animal_sound(individual_animal)
    print(individual_animal.describe())
    print()


# ============================================================================
# ENCAPSULATION - PRIVATE AND PUBLIC ATTRIBUTES
# ============================================================================

class BankAccount:
    """A class demonstrating encapsulation"""
    
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self._balance = balance        # Protected (single underscore)
    
    def deposit(self, amount):
        """Public method"""
        if amount > 0:
            self._balance += amount
            return f"Deposited ${amount}. New balance: ${self._balance}"
        return "Invalid amount"
    
    def withdraw(self, amount):
        """Public method"""
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            return f"Withdrawn ${amount}. New balance: ${self._balance}"
        return "Invalid amount or insufficient funds"
    
    def get_balance(self):
        """Public method to access balance"""
        return f"Balance: ${self._balance}"
    
    def _calculate_interest(self):
        """Protected method - intended for internal use"""
        return self._balance * 0.05

# Using encapsulation
account = BankAccount("123456", 1000)
print(account.deposit(500))
print(account.withdraw(200))
print(account.get_balance())


# ============================================================================
# SPECIAL METHODS (MAGIC METHODS / DUNDER METHODS)
# ============================================================================

class Point:
    """A class representing a 2D point"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        """String representation for users (print())"""
        return f"Point({self.x}, {self.y})"
    
    def __repr__(self):
        """Official string representation for developers"""
        return f"Point(x={self.x}, y={self.y})"
    
    def __len__(self):
        """Return length (distance from origin)"""
        return int((self.x**2 + self.y**2)**0.5)
    
    def __eq__(self, other):
        """Check equality"""
        return self.x == other.x and self.y == other.y
    
    def __lt__(self, other):
        """Less than comparison"""
        return len(self) < len(other)
    
    def __add__(self, other):
        """Addition operator"""
        return Point(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        """Subtraction operator"""
        return Point(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar):
        """Multiplication by scalar"""
        return Point(self.x * scalar, self.y * scalar)

# Using special methods
p1 = Point(3, 4)
p2 = Point(1, 2)

print(str(p1))              # Uses __str__
print(repr(p1))             # Uses __repr__
print(f"Distance: {len(p1)}")  # Uses __len__

print(p1 == Point(3, 4))    # Uses __eq__
print(p1 < p2)              # Uses __lt__

p3 = p1 + p2                # Uses __add__
print(f"p1 + p2 = {p3}")

p4 = p1 - p2                # Uses __sub__
print(f"p1 - p2 = {p4}")

p5 = p1 * 2                 # Uses __mul__
print(f"p1 * 2 = {p5}")


# ============================================================================
# PROPERTY DECORATOR (@property)
# ============================================================================

class Rectangle:
    """A class using @property for controlled access"""
    
    def __init__(self, width, height):
        self._width = width
        self._height = height
    
    @property
    def width(self):
        """Getter for width"""
        return self._width
    
    @width.setter
    def width(self, value):
        """Setter for width with validation"""
        if value > 0:
            self._width = value
        else:
            raise ValueError("Width must be positive")
    
    @property
    def height(self):
        """Getter for height"""
        return self._height
    
    @height.setter
    def height(self, value):
        """Setter for height with validation"""
        if value > 0:
            self._height = value
        else:
            raise ValueError("Height must be positive")
    
    @property
    def area(self):
        """Computed property - read-only"""
        return self._width * self._height
    
    @property
    def perimeter(self):
        """Computed property - read-only"""
        return 2 * (self._width + self._height)

# Using property decorator
rect = Rectangle(5, 3)
print(f"Width: {rect.width}, Height: {rect.height}")
print(f"Area: {rect.area}")
print(f"Perimeter: {rect.perimeter}")

# Setting using setter
rect.width = 10
rect.height = 4
print(f"New area: {rect.area}")

# Invalid assignment triggers setter validation
# rect.width = -5  # ValueError: Width must be positive


# ============================================================================
# STATIC METHODS (@staticmethod)
# ============================================================================

class Math:
    """A class with static methods"""
    
    @staticmethod
    def add(a, b):
        """Static method - doesn't use self or cls"""
        return a + b
    
    @staticmethod
    def multiply(a, b):
        """Static method"""
        return a * b

# Using static methods (no instance needed)
print(f"10 + 5 = {Math.add(10, 5)}")
print(f"10 * 5 = {Math.multiply(10, 5)}")


# ============================================================================
# ABSTRACT CLASSES
# ============================================================================

from abc import ABC, abstractmethod

class Vehicle(ABC):
    """Abstract base class - cannot be instantiated"""
    
    def __init__(self, brand):
        self.brand = brand
    
    @abstractmethod
    def start(self):
        """Abstract method - must be implemented by subclasses"""
    
    @abstractmethod
    def stop(self):
        """Abstract method"""
    
    def honk(self):
        """Concrete method - can be used by subclasses"""
        return f"{self.brand} vehicle honks!"

class Motorcycle(Vehicle):
    """Concrete implementation of abstract class"""
    
    def start(self):
        return f"{self.brand} motorcycle started with a kick start"
    
    def stop(self):
        return f"{self.brand} motorcycle stopped"

class Truck(Vehicle):
    """Another concrete implementation"""
    
    def start(self):
        return f"{self.brand} truck started with engine roar"
    
    def stop(self):
        return f"{self.brand} truck stopped"

# Using abstract classes
# vehicle = Vehicle("Generic")  # TypeError: Can't instantiate abstract class

motorcycle = Motorcycle("Harley")
truck = Truck("Volvo")

print(motorcycle.start())
print(motorcycle.honk())
print(motorcycle.stop())

print(truck.start())
print(truck.honk())
print(truck.stop())


# ============================================================================
# MULTIPLE INHERITANCE
# ============================================================================

class Flyer:
    """Mixin class for flying ability"""
    
    def fly(self):
        return "Flying..."

class Swimmer:
    """Mixin class for swimming ability"""
    
    def swim(self):
        return "Swimming..."

class Duck(Flyer, Swimmer):
    """Duck inherits from both Flyer and Swimmer"""
    
    def __init__(self, name):
        self.name = name
    
    def quack(self):
        return f"{self.name} quacks"

# Using multiple inheritance
duck = Duck("Donald")
print(duck.quack())
print(duck.fly())
print(duck.swim())


# ============================================================================
# METHOD RESOLUTION ORDER (MRO)
# ============================================================================

class A:
    def method(self):
        return "A's method"

class B(A):
    def method(self):
        return "B's method"

class C(A):
    def method(self):
        return "C's method"

class D(B, C):
    pass

# Check Method Resolution Order
print(f"MRO for D: {[cls.__name__ for cls in D.__mro__]}")

d = D()
print(d.method())  # Uses B's method (first in MRO after D)


# ============================================================================
# COMPOSITION (HAS-A RELATIONSHIP)
# ============================================================================

class Engine:
    """Engine class"""
    
    def __init__(self, horsepower):
        self.horsepower = horsepower
    
    def start(self):
        return f"Engine with {self.horsepower} HP started"

class Automobile:
    """Automobile class using composition - renamed to avoid conflict"""
    
    def __init__(self, brand, engine_obj):
        self.brand = brand
        self.engine = engine_obj  # HAS-A Engine
    
    def drive(self):
        return f"{self.brand} is driving. {self.engine.start()}"

# Using composition
engine = Engine(200)
auto = Automobile("BMW", engine)
print(auto.drive())


# ============================================================================
# REAL-WORLD EXAMPLE: BANK SYSTEM
# ============================================================================

class Account(ABC):
    """Abstract base account class"""
    
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self._balance = balance
        self.transactions = []
    
    @abstractmethod
    def get_interest_rate(self):
        pass
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.transactions.append(f"Deposit: +${amount}")
            return f"Deposited ${amount}"
        return "Invalid amount"
    
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            self.transactions.append(f"Withdrawal: -${amount}")
            return f"Withdrew ${amount}"
        return "Insufficient funds"
    
    @property
    def balance(self):
        return self._balance
    
    def apply_interest(self):
        interest = self._balance * self.get_interest_rate()
        self._balance += interest
        self.transactions.append(f"Interest: +${interest:.2f}")
        return f"Interest applied: ${interest:.2f}"

class SavingsAccount(Account):
    """Savings account with interest"""
    
    def get_interest_rate(self):
        return 0.05  # 5% annual interest

class CheckingAccount(Account):
    """Checking account with lower interest"""
    
    def get_interest_rate(self):
        return 0.01  # 1% annual interest

# Using the bank system
savings = SavingsAccount("ACC001", "John", 1000)
checking = CheckingAccount("ACC002", "Alice", 500)

print(savings.deposit(200))
print(checking.deposit(300))
print(savings.withdraw(100))
print(f"Savings balance: ${savings.balance}")
print(f"Checking balance: ${checking.balance}")

print(savings.apply_interest())
print(checking.apply_interest())

print(f"\nSavings transactions: {savings.transactions}")
print(f"Checking transactions: {checking.transactions}")
