"""
STEP 2: ENCAPSULATION - COMPLETE GUIDE
=======================================

What is Encapsulation?
- The practice of bundling data (variables) and methods together
- Hiding internal details from the outside world
- Controlling access to object's data

Real-World Analogy:
- Car: You see steering wheel, pedals, but not the engine details
- Bank Account: You can deposit/withdraw, but can't directly access internal calculations
- Your Phone: You tap icons, but you don't see the complex code running

Why Encapsulation?
✓ Data Security - prevent unwanted modifications
✓ Data Validation - ensure data is always in valid state
✓ Flexibility - change internal implementation without affecting users
✓ Maintainability - easier to debug and modify
✓ Prevents Misuse - users can't accidentally break things
"""

# ============================================================================
# CONCEPT 1: PUBLIC vs PRIVATE vs PROTECTED ATTRIBUTES
# ============================================================================
"""
In Python, there are 3 levels of access:

1. PUBLIC (no underscore prefix)
   - Can be accessed from anywhere
   - No restrictions
   - Example: self.name = "John"

2. PROTECTED (single underscore prefix)
   - Intended to be internal, but not enforced
   - Convention: "Don't use this outside the class"
   - Example: self._internal = 100
   - Still accessible but signals: "Use with caution"

3. PRIVATE (double underscore prefix)
   - Attempts to prevent access from outside
   - Python name-mangles it
   - Example: self.__secret = 42
   - Difficult (but not impossible) to access from outside

Python Principle: "We're all consenting adults"
- Python doesn't enforce private like Java or C++
- It's a convention and suggestion
- Developers are trusted to follow the rules
"""

# Example: PUBLIC ATTRIBUTES
class PublicExample:
    def __init__(self):
        self.public_var = 10  # Anyone can access/modify

obj = PublicExample()
print(f"Public: {obj.public_var}")  # Can access
obj.public_var = 99                 # Can modify
print(f"Public modified: {obj.public_var}")


# Example: PROTECTED ATTRIBUTES (convention-based)
class ProtectedExample:
    def __init__(self):
        self._protected_var = 20  # Should only be used internally
        
    def get_protected(self):
        return self._protected_var

obj = ProtectedExample()
print(f"\nProtected: {obj.get_protected()}")  # Use the method
print(f"Can still access: {obj._protected_var}")  # Can still access, but shouldn't


# Example: PRIVATE ATTRIBUTES (name mangling)
class PrivateExample:
    def __init__(self):
        self.__private_var = 30  # Private, name-mangled
    
    def get_private(self):
        return self.__private_var

obj = PrivateExample()
print(f"\nPrivate: {obj.get_private()}")  # Use the method
# obj.__private_var  # This will raise an error!
print(f"Actually stored as: {obj._PrivateExample__private_var}")  # Name mangling


# ============================================================================
# CONCEPT 2: GETTERS AND SETTERS
# ============================================================================
"""
Getters: Methods that return the value of a private attribute
Setters: Methods that set the value of a private attribute

Why use them?
- Validate data before storing
- Perform calculations
- Control who can access/modify
- Change internal representation without affecting external code

Traditional approach (before @property):
"""

class BankAccountTraditional:
    def __init__(self, balance=0):
        self.__balance = balance  # Private
    
    def get_balance(self):
        """Getter - return balance"""
        return self.__balance
    
    def set_balance(self, amount):
        """Setter - set balance with validation"""
        if amount < 0:
            print("Error: Balance cannot be negative!")
            return False
        self.__balance = amount
        return True
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

account = BankAccountTraditional(1000)
print(f"\nTraditional getter: {account.get_balance()}")
account.set_balance(2000)
print(f"After setter: {account.get_balance()}")
account.set_balance(-100)  # Validation prevents this
print(f"After invalid setter: {account.get_balance()}")


# ============================================================================
# CONCEPT 3: THE @property DECORATOR (PYTHONIC WAY)
# ============================================================================
"""
@property decorator allows you to:
- Access private attributes like public ones (without parentheses)
- Still maintain validation and control

Syntax:
    @property
    def attribute(self):
        return self.__attribute
    
    @attribute.setter
    def attribute(self, value):
        self.__attribute = value

Benefits:
✓ Looks like: obj.balance (not obj.get_balance())
✓ Still validates: setter checks the value
✓ Can change implementation without affecting code using it
"""

class BankAccount:
    """Bank account with @property decorator"""
    
    def __init__(self, balance=0):
        self.__balance = balance
        self.__transaction_limit = 5000
    
    @property
    def balance(self):
        """Getter - accessed like: account.balance"""
        return self.__balance
    
    @balance.setter
    def balance(self, amount):
        """Setter - with validation"""
        if amount < 0:
            raise ValueError("Balance cannot be negative!")
        self.__balance = amount
    
    @property
    def transaction_limit(self):
        return self.__transaction_limit
    
    @transaction_limit.setter
    def transaction_limit(self, limit):
        if limit < 100:
            raise ValueError("Minimum transaction limit is $100")
        self.__transaction_limit = limit
    
    def deposit(self, amount):
        if amount > self.transaction_limit:
            raise ValueError(f"Amount exceeds limit of ${self.transaction_limit}")
        self.balance += amount
        return f"Deposited ${amount}. New balance: ${self.balance}"
    
    def withdraw(self, amount):
        if amount > self.transaction_limit:
            raise ValueError(f"Amount exceeds limit of ${self.transaction_limit}")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return f"Withdrew ${amount}. New balance: ${self.balance}"

# Using @property
account = BankAccount(1000)
print(f"\n--- Using @property ---")
print(f"Balance: ${account.balance}")  # Looks like direct access!
print(account.deposit(500))
print(f"New balance: ${account.balance}")

try:
    account.balance = -100  # Setter with validation
except ValueError as e:
    print(f"Error: {e}")

try:
    account.withdraw(2000)  # Validation prevents
except ValueError as e:
    print(f"Error: {e}")


# ============================================================================
# CONCEPT 4: @property.setter AND @property.deleter
# ============================================================================
"""
Complete @property example with getter, setter, and deleter
"""

class Temperature:
    def __init__(self, celsius=0):
        self.__celsius = celsius
    
    @property
    def celsius(self):
        """Get temperature in Celsius"""
        return self.__celsius
    
    @celsius.setter
    def celsius(self, value):
        """Set temperature in Celsius with validation"""
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero!")
        self.__celsius = value
    
    @celsius.deleter
    def celsius(self):
        """Delete temperature"""
        print("Deleting temperature...")
        self.__celsius = None
    
    @property
    def fahrenheit(self):
        """Get temperature in Fahrenheit"""
        return (self.__celsius * 9/5) + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        """Set temperature from Fahrenheit"""
        self.__celsius = (value - 32) * 5/9

# Using all three: getter, setter, deleter
temp = Temperature(25)
print(f"\n--- @property with getter, setter, deleter ---")
print(f"Celsius: {temp.celsius}°C")
print(f"Fahrenheit: {temp.fahrenheit}°F")

temp.fahrenheit = 86  # Set using different unit
print(f"After setting to 86°F: {temp.celsius}°C")

del temp.celsius  # Delete
print(f"After deletion: {temp.celsius}")


# ============================================================================
# CONCEPT 5: ENCAPSULATION IN ACTION - REAL EXAMPLE
# ============================================================================
"""
Let's build a practical example: Student Grade Manager
- Maintains student grades privately
- Validates grades (0-100)
- Calculates GPA only when needed
- Prevents direct modification of sensitive data
"""

class Student:
    """Student with encapsulated grade data"""
    
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = {}  # Private dictionary
        self.__gpa = None
    
    @property
    def grades(self):
        """Get copy of grades (read-only access)"""
        return self.__grades.copy()  # Return copy, not original
    
    def add_grade(self, subject, grade):
        """Add a grade with validation"""
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100")
        
        self.__grades[subject] = grade
        self.__gpa = None  # Reset GPA when new grade added
        print(f"Added {grade} for {subject}")
    
    @property
    def gpa(self):
        """Calculate and return GPA (lazy evaluation)"""
        if self.__gpa is None and self.__grades:
            self.__gpa = sum(self.__grades.values()) / len(self.__grades)
        return self.__gpa
    
    def get_grade(self, subject):
        """Get grade for a specific subject"""
        return self.__grades.get(subject, "No grade found")
    
    def __str__(self):
        return f"{self.name} (ID: {self.student_id}) - GPA: {self.gpa:.2f}"

# Using encapsulation
student = Student("Alice", 101)
print(f"\n--- Encapsulation Example: Student ---")
student.add_grade("Math", 95)
student.add_grade("English", 87)
student.add_grade("Science", 92)

print(f"Grades: {student.grades}")
print(f"GPA: {student.gpa:.2f}")
print(student)

# Can't directly modify grades (if we had protection)
grades_copy = student.grades
grades_copy["Math"] = 0  # Modifying copy doesn't affect original
print(f"After modifying copy: {student.grades['Math']}")  # Still 95


# ============================================================================
# CONCEPT 6: PROPERTY WITH COMPUTED VALUES
# ============================================================================
"""
Sometimes a property doesn't store a value, but computes it
This is encapsulation too - hiding the calculation
"""

class Rectangle:
    def __init__(self, width, height):
        self.__width = width
        self.__height = height
    
    @property
    def width(self):
        return self.__width
    
    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("Width must be positive")
        self.__width = value
    
    @property
    def height(self):
        return self.__height
    
    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("Height must be positive")
        self.__height = value
    
    @property
    def area(self):
        """Computed property - no setter needed"""
        return self.__width * self.__height
    
    @property
    def perimeter(self):
        """Computed property - no setter needed"""
        return 2 * (self.__width + self.__height)
    
    @property
    def is_square(self):
        """Computed property - boolean"""
        return self.__width == self.__height

# Using computed properties
rect = Rectangle(5, 10)
print(f"\n--- Computed Properties ---")
print(f"Area: {rect.area}")              # Computed on-the-fly
print(f"Perimeter: {rect.perimeter}")    # Computed on-the-fly
print(f"Is square: {rect.is_square}")    # Computed on-the-fly

rect.width = 10
print(f"After making square - Is square: {rect.is_square}")


# ============================================================================
# CONCEPT 7: WHEN TO USE ENCAPSULATION
# ============================================================================
"""
Use Encapsulation When:
✓ Data needs validation (age > 0, email format valid)
✓ Data should be read-only (user ID, creation date)
✓ Data depends on other data (GPA depends on grades)
✓ You might need to change implementation later
✓ You want to prevent accidental misuse

Don't Over-Encapsulate:
✗ Simple data that never needs validation
✗ Data that's meant to be freely modified
✗ Small scripts that don't need complexity

Rule of Thumb:
- Start simple (public attributes)
- Add encapsulation only when needed
- Follow: "Explicit is better than implicit" (Python Zen)
"""


# ============================================================================
# KEY TAKEAWAYS FOR STEP 2
# ============================================================================
"""
✓ Public (no prefix): Freely accessible
✓ Protected (_prefix): Convention - use carefully
✓ Private (__prefix): Name-mangled, intended internal use

✓ @property: Makes methods look like attributes (cleaner code)
✓ @property.setter: Validates before setting value
✓ @property.deleter: Clean up when deleted

✓ Benefits: Data validation, security, flexibility, maintainability

✓ Encapsulation is about controlling access and maintaining data integrity

NEXT: Practice with exercises in 02_exercises.py
"""
