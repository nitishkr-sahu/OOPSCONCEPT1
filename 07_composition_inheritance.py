"""
STEP 7: COMPOSITION vs INHERITANCE
===================================

Composition: "Has-A" relationship
- Class contains instances of other classes
- Object owns/contains other objects

Inheritance: "IS-A" relationship  
- Class extends another class
- Object is a specialized version

Key Principle: "Prefer Composition Over Inheritance"
"""

# ============================================================================
# CONCEPT 1: COMPOSITION vs INHERITANCE
# ============================================================================

# BAD: Using inheritance when composition is better
class BadCar(object):
    """Wrong hierarchy - Car IS-A doesn't make sense"""
    def __init__(self):
        self.engine = "V8"
        self.wheels = 4
    
    def drive(self):
        return "Driving"

# GOOD: Using composition
class Engine:
    def __init__(self, type_):
        self.type = type_
    
    def start(self):
        return f"{self.type} engine started"

class Wheels:
    def __init__(self, count):
        self.count = count
    
    def rotate(self):
        return f"{self.count} wheels rotating"

class GoodCar:
    """Car HAS-A engine and wheels"""
    def __init__(self, engine_type, wheel_count):
        self.engine = Engine(engine_type)
        self.wheels = Wheels(wheel_count)
    
    def drive(self):
        return f"{self.engine.start()} with {self.wheels.count} wheels"

# ============================================================================
# CONCEPT 2: WHEN TO USE EACH
# ============================================================================
"""
Use Inheritance (IS-A):
✓ Real specialization (Dog IS-A Animal)
✓ Clear hierarchy
✓ Shared behavior and state

Use Composition (HAS-A):
✓ Ownership relationship
✓ Flexibility
✓ Avoids deep hierarchies
✓ Easier to change implementations

Rule of Thumb:
- Try composition first
- Use inheritance only when truly appropriate
- Composition is more flexible and testable
"""

# ============================================================================
# CONCEPT 3: REAL EXAMPLES
# ============================================================================

# Example 1: Person and Address (Composition)
class Address:
    def __init__(self, street, city):
        self.street = street
        self.city = city

class Person:
    def __init__(self, name, address):
        self.name = name
        self.address = address  # HAS-A address

# Example 2: Circle inheriting from Shape (Inheritance) - CORRECT use
class Shape:
    def area(self):
        pass

class Circle(Shape):  # IS-A Shape
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2

print("\n--- Composition vs Inheritance ---")
addr = Address("123 Main St", "NYC")
person = Person("Alice", addr)
print(f"{person.name} lives at {person.address.street}")

circle = Circle(5)
print(f"Circle area: {circle.area()}")
