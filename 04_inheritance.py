"""
STEP 4: INHERITANCE - COMPLETE GUIDE
=====================================

What is Inheritance?
- The ability of a class to inherit attributes and methods from another class
- Creating hierarchy: Parent class → Child class
- Child class EXTENDS or SPECIALIZES parent class
- Promotes code reuse and organization

Real-World Analogy:
- Animal (parent) → Dog (child), Cat (child)
- Vehicle (parent) → Car (child), Bike (child), Truck (child)
- Employee (parent) → Manager (child), Developer (child), Designer (child)

Why Inheritance?
✓ Code Reuse - don't repeat common code
✓ Organization - logical hierarchy
✓ Extensibility - easy to add new types
✓ Maintainability - change parent, affects all children
✓ Polymorphism - treat different types uniformly
"""

# ============================================================================
# CONCEPT 1: BASIC INHERITANCE SYNTAX
# ============================================================================
"""
Syntax:
    class Parent:
        def __init__(self, name):
            self.name = name
        
        def speak(self):
            return f"{self.name} makes a sound"

    class Child(Parent):  # Child inherits from Parent
        pass

When you create a Child:
- It has all attributes from Parent.__init__()
- It has all methods from Parent

- It can add its own attributes and methods
"""

# Example: Animal → Dog
class Animal:
    """Parent class"""
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def speak(self):
        return f"{self.name} makes a sound"
    
    def move(self):
        return f"{self.name} is moving"

class Dog(Animal):  # Dog inherits from Animal
    """Child class - no additional code needed yet"""
    pass

# Using inheritance
dog = Dog("Buddy", "Canine")
print("\n--- Basic Inheritance ---")
print(f"Name: {dog.name}")           # Inherited from Animal
print(f"Species: {dog.species}")     # Inherited from Animal
print(dog.speak())                   # Inherited method
print(dog.move())                    # Inherited method


# ============================================================================
# CONCEPT 2: EXTENDING THE CHILD CLASS
# ============================================================================
"""
Child classes can:
- Use parent's __init__() method
- Add their own attributes
- Add their own methods
- OVERRIDE parent methods with new behavior
"""

class Cat(Animal):
    """Cat class - extends Animal"""
    
    def __init__(self, name, species, indoor=True):
        # Call parent's __init__() using super()
        super().__init__(name, species)
        # Add cat-specific attribute
        self.indoor = indoor
    
    def speak(self):
        """Override - provide different implementation"""
        return f"{self.name} says: Meow!"
    
    def scratch(self):
        """New method specific to cats"""
        return f"{self.name} is scratching furniture"

# Using extended child class
cat = Cat("Whiskers", "Feline", indoor=True)
print("\n--- Extended Child Class ---")
print(f"Name: {cat.name}")           # From parent
print(f"Species: {cat.species}")     # From parent
print(f"Indoor: {cat.indoor}")       # From child
print(cat.speak())                   # Overridden method
print(cat.scratch())                 # New method


# ============================================================================
# CONCEPT 3: THE super() FUNCTION
# ============================================================================
"""
super() allows child to:
- Call parent's __init__()
- Call parent's methods
- Avoid code duplication

Without super() (code duplication):
    class Dog(Animal):
        def __init__(self, name, species, breed):
            self.name = name              # Duplicate!
            self.species = species        # Duplicate!
            self.breed = breed

With super() (clean):
    class Dog(Animal):
        def __init__(self, name, species, breed):
            super().__init__(name, species)  # Call parent's __init__
            self.breed = breed
"""

class Bird(Animal):
    """Bird class using super()"""
    
    def __init__(self, name, species, can_fly=True):
        super().__init__(name, species)  # Initialize parent attributes
        self.can_fly = can_fly
    
    def speak(self):
        """Override speak"""
        return f"{self.name} chirps"
    
    def fly(self):
        """New method"""
        if self.can_fly:
            return f"{self.name} is flying"
        return f"{self.name} cannot fly"

# Using super()
bird = Bird("Tweety", "Parakeet", can_fly=True)
print("\n--- Using super() ---")
print(f"Name: {bird.name}")          # From parent (via super)
print(f"Can fly: {bird.can_fly}")    # From child
print(bird.speak())                  # Overridden with super
print(bird.fly())                    # New method


# ============================================================================
# CONCEPT 4: METHOD OVERRIDING
# ============================================================================
"""
METHOD OVERRIDING:
- Child class defines a method with the same name as parent
- Child's version REPLACES parent's version
- Used to customize behavior for specific child classes

Key Points:
- Signature should be same (same parameter names)
- Can call parent's method using super().method_name()
- Enables polymorphism
"""

class Shape:
    """Parent class"""
    def __init__(self, color):
        self.color = color
    
    def describe(self):
        return f"Shape with {self.color} color"
    
    def area(self):
        return "Unknown"

class Circle(Shape):
    """Circle class - overrides methods"""
    
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius
    
    def describe(self):
        """Override describe with specific info"""
        return f"Circle with {self.color} color and radius {self.radius}"
    
    def area(self):
        """Override area with circle formula"""
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    """Rectangle class - overrides methods"""
    
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height
    
    def describe(self):
        """Override describe"""
        return f"Rectangle: {self.width}x{self.height}, {self.color}"
    
    def area(self):
        """Override area with rectangle formula"""
        return self.width * self.height

# Method overriding
print("\n--- Method Overriding ---")
circle = Circle("red", 5)
rectangle = Rectangle("blue", 4, 6)

print(circle.describe())             # Circle's version
print(f"Area: {circle.area()}")      # Circle's version
print()
print(rectangle.describe())          # Rectangle's version
print(f"Area: {rectangle.area()}")   # Rectangle's version


# ============================================================================
# CONCEPT 5: POLYMORPHISM (TREATING DIFFERENT TYPES THE SAME)
# ============================================================================
"""
POLYMORPHISM:
- "Poly" = many, "morph" = form
- Ability to use different types through same interface
- Call same method on different objects, different results

This is WHERE INHERITANCE'S POWER SHINES!
"""

# Different animals, same method
animals = [
    Dog("Buddy", "Canine"),
    Cat("Whiskers", "Feline"),
    Bird("Tweety", "Parakeet")
]

print("\n--- Polymorphism ---")
print("All animals speak:")
for animal in animals:
    print(f"  {animal.speak()}")  # Each animal speaks differently!

# Polymorphic function - works with any animal
def animal_concert(animals_list):
    """Make all animals speak"""
    print("\nAnimal Concert:")
    for animal in animals_list:
        print(f"  {animal.speak()}")
    print()

animal_concert(animals)


# ============================================================================
# CONCEPT 6: CHECKING INHERITANCE WITH isinstance() AND type()
# ============================================================================
"""
isinstance(obj, ClassName):
- Returns True if obj is instance of ClassName or its child
- PREFERRED for checking

type(obj):
- Returns exact type
- Doesn't account for inheritance
"""

dog = Dog("Buddy", "Canine")
print("\n--- Checking Types ---")
print(f"isinstance(dog, Dog): {isinstance(dog, Dog)}")        # True
print(f"isinstance(dog, Animal): {isinstance(dog, Animal)}")  # True (inherited)
print(f"type(dog) == Dog: {type(dog) == Dog}")                # True
print(f"type(dog) == Animal: {type(dog) == Animal}")          # False

# Use isinstance for flexibility
def describe_animal(animal):
    if isinstance(animal, Dog):
        print(f"{animal.name} is a dog")
    elif isinstance(animal, Cat):
        print(f"{animal.name} is a cat")
    elif isinstance(animal, Bird):
        print(f"{animal.name} is a bird")
    elif isinstance(animal, Animal):
        print(f"{animal.name} is an animal")

describe_animal(dog)  # dog is a dog


# ============================================================================
# CONCEPT 7: COMPLETE REAL-WORLD EXAMPLE
# ============================================================================
"""
Let's build a complete employee hierarchy:
- Employee (parent) - common attributes and methods
- Manager (child) - extends employee, adds team management
- Developer (child) - extends employee, adds coding skills
"""

class Employee:
    """Parent class for all employees"""
    company_name = "TechCorp"
    total_employees = 0
    
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        Employee.total_employees += 1
    
    def get_info(self):
        return f"{self.name} (ID: {self.emp_id}) - ${self.salary}/year"
    
    def give_raise(self, amount):
        self.salary += amount
        return f"{self.name} got a raise! New salary: ${self.salary}"

class Manager(Employee):
    """Manager class - inherits from Employee"""
    
    def __init__(self, emp_id, name, salary, team_size=0):
        super().__init__(emp_id, name, salary)
        self.team_size = team_size
    
    def get_info(self):
        """Override to include team info"""
        base_info = super().get_info()
        return f"{base_info} (Manager of {self.team_size} people)"
    
    def add_team_member(self):
        self.team_size += 1
        return f"Team size now: {self.team_size}"

class Developer(Employee):
    """Developer class - inherits from Employee"""
    
    def __init__(self, emp_id, name, salary, language="Python"):
        super().__init__(emp_id, name, salary)
        self.language = language
        self.lines_of_code = 0
    
    def get_info(self):
        """Override to include language info"""
        base_info = super().get_info()
        return f"{base_info} (Specializes in {self.language})"
    
    def write_code(self, lines):
        self.lines_of_code += lines
        return f"{self.name} wrote {lines} lines of code. Total: {self.lines_of_code}"

# Using the inheritance hierarchy
print("\n--- Real-World Employee Hierarchy ---")
manager = Manager("M001", "Alice", 100000, 5)
dev1 = Developer("D001", "Bob", 80000, "Python")
dev2 = Developer("D002", "Charlie", 75000, "JavaScript")

print(manager.get_info())
print(dev1.get_info())
print(dev2.get_info())
print()
print(manager.add_team_member())
print(dev1.write_code(150))
print(dev2.write_code(200))
print(manager.give_raise(10000))


# ============================================================================
# CONCEPT 8: UNDERSTANDING THE INHERITANCE CHAIN
# ============================================================================
"""
Every class inherits from 'object' by default:

object (base of all classes)
  ↓
Employee
  ↓
Manager / Developer

This gives you built-in methods like:
- __str__() - string representation
- __repr__() - for developers
- __eq__() - equality comparison
"""

print("\n--- Inheritance Chain ---")
print(f"Manager MRO: {Manager.__mro__}")
# Output: (<class 'Manager'>, <class 'Employee'>, <class 'object'>)

# You can check if class is subclass
print(f"Is Manager a subclass of Employee? {issubclass(Manager, Employee)}")
print(f"Is Manager a subclass of object? {issubclass(Manager, object)}")


# ============================================================================
# KEY TAKEAWAYS FOR STEP 4
# ============================================================================
"""
✓ INHERITANCE: Child class inherits from parent using class Child(Parent)
✓ SUPER(): Call parent's methods with super().method_name()
✓ METHOD OVERRIDING: Child redefines parent's method
✓ POLYMORPHISM: Different types, same interface
✓ isinstance(): Check if object is instance of class or parent
✓ Hierarchy: Parent → Child → Grandchild (can extend down)

Benefits:
✓ Code reuse - write once, use everywhere
✓ Organization - logical structure
✓ Extensibility - easy to add new types
✓ Polymorphism - flexible code

NEXT: Practice with exercises in 04_exercises.py
"""
