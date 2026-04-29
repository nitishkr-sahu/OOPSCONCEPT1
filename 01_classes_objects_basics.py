"""
STEP 1: CLASSES & OBJECTS - FUNDAMENTALS
==========================================

What is a Class?
- A blueprint/template for creating objects
- Defines what data (attributes) an object will have
- Defines what actions (methods) an object can perform

What is an Object?
- An instance/specific example of a class
- Each object has its own data and can perform actions

Real-World Analogy:
- Class = Blueprint of a car
- Object = Actual car you drive (Toyota Camry, Honda Civic, etc.)
"""

# ============================================================================
# CONCEPT 1: BASIC CLASS SYNTAX
# ============================================================================

class Animal:
    """This is our first class - a Dog"""
    pass
        

# Create an object from Dog class
my_animal = Animal()
print(f"Type of my_dog: {type(my_animal)}")  # <class '__main__.Dog'>
print(f"Is my_dog a Dog? {isinstance(my_animal, Animal)}")  # True


# ============================================================================
# CONCEPT 2: THE __init__() CONSTRUCTOR METHOD
# ============================================================================
"""
__init__() is a special method (dunder method = double underscore)
- Runs AUTOMATICALLY when you create an object
- Initializes/sets up the object with starting data
- Think of it as: "Tell the dog its properties when it's born"
"""

class Dog: # type: ignore
    """Dog class with initialization"""
    
    def __init__(self, name, age, breed):
        """
        Constructor - runs when Dog object is created
        
        Args:
            name: Dog's name
            age: Dog's age in years
            breed: Dog's breed
        """
        # These are INSTANCE VARIABLES (belong to specific dog)
        self.name = name
        self.age = age
        self.breed = breed

# Create dog objects
dog1 = Dog("Buddy", 5, "Golden Retriever")
dog2 = Dog("Max", 3, "German Shepherd")

print(f"\nDog 1: {dog1.name}, Age: {dog1.age}, Breed: {dog1.breed}")
print(f"Dog 2: {dog2.name}, Age: {dog2.age}, Breed: {dog2.breed}")

# Each object has its OWN data
print(f"\ndog1.name = '{dog1.name}'")
print(f"dog2.name = '{dog2.name}'")
print(f"Are they the same? {dog1.name == dog2.name}")  # False


# ============================================================================
# CONCEPT 3: INSTANCE VARIABLES
# ============================================================================
"""
Instance variables:
- Store data unique to each object
- Defined with self.variable_name = value
- Each object has its own copy

Example: dog1 and dog2 both have a 'name', but different values
"""

print("\n--- Instance Variables Example ---")

class Person:
    def __init__(self, name, age):
        self.name = name      # Instance variable
        self.age = age        # Instance variable

person1 = Person("Alice", 25)
person2 = Person("Bob", 30)

print(f"person1.name = {person1.name}")
print(f"person2.name = {person2.name}")

# Can modify instance variables
person1.age = 26
print(f"After updating: person1.age = {person1.age}")  # 26
print(f"person2.age stays: {person2.age}")  # 30 (unchanged)


# ============================================================================
# CONCEPT 4: INSTANCE METHODS
# ============================================================================
"""
Methods = Functions inside a class
- Take 'self' as first parameter (refers to the object calling the method)
- Can access instance variables using self.variable_name
- Can modify instance variables
"""

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    # Instance method - takes self as first parameter
    def bark(self):
        """Dog barks"""
        return f"{self.name} says: Woof! Woof!"
    
    def get_older(self):
        """Dog has a birthday"""
        self.age += 1  # Modify instance variable
        return f"{self.name} is now {self.age} years old"
    
    def introduce(self):
        """Dog introduces itself"""
        return f"I'm {self.name}, and I'm {self.age} years old"

# Create dog
dog = Dog("Buddy", 5)

# Call methods
print("\n--- Methods Example ---")
print(dog.bark())           # Buddy says: Woof! Woof!
print(dog.introduce())     # I'm Buddy, and I'm 5 years old
print(dog.get_older())     # Buddy is now 6 years old
print(dog.introduce())     # I'm Buddy, and I'm 6 years old


# ============================================================================
# CONCEPT 5: THE 'self' PARAMETER EXPLAINED
# ============================================================================
"""
self = represents the object itself
- When you call dog.bark(), Python automatically passes dog as 'self'
- self.name accesses the dog's name
- self.age accesses the dog's age

Behind the scenes:
dog.bark()          is actually equivalent to   Dog.bark(dog)
dog.introduce()     is actually equivalent to   Dog.introduce(dog)
"""

print("\n--- Understanding 'self' ---")

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def drive(self):
        print(f"Driving {self.brand} {self.model}")
        print(f"self refers to: {self}")  # Shows object memory address
        return f"{self.brand} {self.model} is driving"

car1 = Car("Toyota", "Camry")
car2 = Car("Honda", "Civic")

print("Calling car1.drive():")
result = car1.drive()
print(f"Result: {result}\n")

print("Calling car2.drive():")
result = car2.drive()
print(f"Result: {result}\n")


# ============================================================================
# CONCEPT 6: COMPLETE EXAMPLE - BANK ACCOUNT
# ============================================================================
"""
Let's build a complete example combining everything:
- __init__ to initialize account
- Instance variables (account_number, balance)
- Instance methods (deposit, withdraw, check_balance)
"""

class BankAccount:
    """A simple bank account class"""
    
    def __init__(self, account_holder, initial_balance=0):
        """Initialize a bank account"""
        self.account_holder = account_holder
        self.balance = initial_balance

        self.transactions = []  # List to track transactions
    
    def deposit(self, amount):
        """Deposit money into account"""
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposit: +${amount}")
            return f"Deposited ${amount}. New balance: ${self.balance}"
        else:
            return "Deposit amount must be positive"
    
    def withdraw(self, amount):
        """Withdraw money from account"""
        if amount > self.balance:
            return f"Insufficient funds. Balance: ${self.balance}"
        elif amount > 0:
            self.balance -= amount
            self.transactions.append(f"Withdraw: -${amount}")
            return f"Withdrew ${amount}. New balance: ${self.balance}"
        else:
            return "Withdrawal amount must be positive"
    
    def check_balance(self):
        """Check current balance"""
        return f"Account holder: {self.account_holder}\nCurrent balance: ${self.balance}"
    
    def show_transactions(self):
        """Show all transactions"""
        print(f"\n--- Transactions for {self.account_holder} ---")
        for transaction in self.transactions:
            print(transaction)

# Use the class
print("\n--- Bank Account Example ---")
account = BankAccount("John Doe", 1000)
print(account.check_balance())
print(f"\n{account.deposit(500)}")
print(f"{account.withdraw(200)}")
print(f"{account.withdraw(2000)}")  # Will fail
account.show_transactions()


# ============================================================================
# KEY TAKEAWAYS FOR STEP 1
# ============================================================================
"""
✓ Class = Blueprint, Object = Instance of that blueprint
✓ __init__() runs when object is created and initializes data
✓ Instance variables (self.name) store unique data for each object
✓ Instance methods (def method(self)) are actions objects can perform
✓ 'self' refers to the object calling the method
✓ Each object has its own copy of variables and can call methods

NEXT: Practice with exercises in 01_exercises.py
"""
