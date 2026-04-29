"""
STEP 5: MULTIPLE INHERITANCE & MRO (METHOD RESOLUTION ORDER)
=============================================================

What is Multiple Inheritance?
- A class inheriting from MORE than one parent class
- Gets methods and attributes from all parents
- More complex than single inheritance
- Requires understanding MRO (Method Resolution Order)

Real-World Analogy:
- Student: inherits from Person + Scholar
- Flying Car: inherits from Car + Airplane
- Teacher: inherits from Person + Educator

Why Multiple Inheritance?
✓ Combine multiple behaviors
✓ Mixin pattern for code reuse
✓ Flexible class composition
⚠️ Can be complex - use with caution!
"""

# ============================================================================
# CONCEPT 1: BASIC MULTIPLE INHERITANCE
# ============================================================================
"""
Syntax:
    class Child(Parent1, Parent2, Parent3):
        pass

The child inherits from all parents in order.
"""

class Animal:
    def __init__(self, name):
        self.name = name
    def eat(self):
        return f"{self.name} eats"

class Flyer:
    def fly(self):
        return f"{self.name} flies"

class Swimmer:
    def swim(self):
        return f"{self.name} swims"

# Duck inherits from all three
class Duck(Animal, Flyer, Swimmer):
    pass

duck = Duck("Donald")
print("\n--- Multiple Inheritance ---")
print(duck.eat())   # From Animal
print(duck.fly())   # From Flyer
print(duck.swim())  # From Swimmer


# ============================================================================
# CONCEPT 2: MRO (METHOD RESOLUTION ORDER)
# ============================================================================
"""
MRO (Method Resolution Order):
- Order in which Python looks for methods and attributes
- Uses C3 Linearization algorithm
- Follows left-to-right, depth-first order
- Can be viewed with: Class.__mro__ or Class.mro()

Example:
    class A: pass
    class B(A): pass
    class C(A): pass
    class D(B, C): pass
    
    print(D.__mro__)
    # Output: (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)

Rules:
1. Left-to-right: Check first parent before second
2. Depth-first: Go down one parent line completely before next
3. Child before parent: Check child before parent
4. Parent order preserved: Don't reverse parent order
"""

class Base:
    def method(self):
        return "Base"

class Parent1(Base):
    def method(self):
        return "Parent1"

class Parent2(Base):
    def method(self):
        return "Parent2"

class Child(Parent1, Parent2):
    pass

print("\n--- MRO Example ---")
print(f"MRO: {Child.__mro__}")
# (<class 'Child'>, <class 'Parent1'>, <class 'Parent2'>, <class 'Base'>, <class 'object'>)

child = Child()
print(f"Method result: {child.method()}")  # Returns "Parent1" (first parent)


# ============================================================================
# CONCEPT 3: DIAMOND PROBLEM
# ============================================================================
"""
Diamond Problem:
    A
   / \\
  B   C
   \\ /
    D

When D inherits from B and C, which both inherit from A:
- Which version of A's methods does D use?
- Python solves this with MRO (C3 Linearization)

Python guarantees:
- Each parent appears only once
- Respects left-to-right order
- Child classes before parents
"""

class A:
    def method(self):
        return "A"

class B(A):
    def method(self):
        return "B"

class C(A):
    def method(self):
        return "C"

class D(B, C):
    pass

print("\n--- Diamond Problem ---")
print(f"D's MRO: {D.__mro__}")
d = D()
print(f"Result: {d.method()}")  # B (first parent in order)


# ============================================================================
# CONCEPT 4: SUPER() WITH MULTIPLE INHERITANCE
# ============================================================================
"""
super() with multiple inheritance:
- Calls next class in MRO, not necessarily parent
- Enables cooperative multiple inheritance
- Each class calls super() to continue up the chain

Pattern:
    class A:
        def method(self):
            return "A"
    
    class B(A):
        def method(self):
            return super().method() + " -> B"
    
    class C(A):
        def method(self):
            return super().method() + " -> C"
    
    class D(B, C):
        def method(self):
            return super().method() + " -> D"
"""

class Logger:
    def log(self):
        return "Logging"

class Validator:
    def validate(self):
        return "Validating"

class DataProcessor(Logger, Validator):
    def process(self):
        log_result = super().log()
        validate_result = super().validate()
        return f"{log_result}, {validate_result}, Processing"

processor = DataProcessor()
print("\n--- super() with Multiple Inheritance ---")
print(processor.process())


# ============================================================================
# CONCEPT 5: MIXIN PATTERN
# ============================================================================
"""
Mixin:
- A class designed to be inherited alongside other classes
- Provides additional functionality
- Usually small, focused on one feature
- Name often ends with 'Mixin' or 'Mix'

Advantages:
✓ Code reuse
✓ Flexible combinations
✓ Single responsibility
✓ Easy to test

Common Pattern:
    class Feature1Mixin: ...
    class Feature2Mixin: ...
    class MainClass(Feature1Mixin, Feature2Mixin): ...
"""

class TimestampMixin:
    """Adds timestamp capability"""
    def get_timestamp(self):
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

class JSONMixin:
    """Adds JSON export capability"""
    def to_json(self):
        import json
        return json.dumps(self.__dict__)

class HTMLMixin:
    """Adds HTML export capability"""
    def to_html(self):
        return "<html><body>" + str(self.__dict__) + "</body></html>"

class Document(TimestampMixin, JSONMixin, HTMLMixin):
    def __init__(self, title):
        self.title = title

doc = Document("My Document")
print("\n--- Mixin Pattern ---")
print(f"Timestamp: {doc.get_timestamp()}")
print(f"JSON: {doc.to_json()}")


# ============================================================================
# CONCEPT 6: REAL-WORLD MULTIPLE INHERITANCE EXAMPLES
# ============================================================================
"""
Real examples where multiple inheritance makes sense:
"""

# Example 1: Vehicle hierarchy
class Engine:
    def start_engine(self):
        return "Engine started"

class Wheels:
    def drive(self):
        return "Driving on wheels"

class Wings:
    def fly(self):
        return "Flying with wings"

class Car(Engine, Wheels):
    pass

class Plane(Engine, Wings):
    pass

class FlyingCar(Engine, Wheels, Wings):
    pass

print("\n--- Real-World Example: FlyingCar ---")
flying_car = FlyingCar()
print(flying_car.start_engine())
print(flying_car.drive())
print(flying_car.fly())

# Example 2: Employee types
class Worker:
    def work(self):
        return "Working"

class Manager:
    def manage(self):
        return "Managing"

class Trainer:
    def train(self):
        return "Training"

class TeamLead(Worker, Manager, Trainer):
    pass

lead = TeamLead()
print("\n--- Real-World Example: TeamLead ---")
print(lead.work())
print(lead.manage())
print(lead.train())


# ============================================================================
# CONCEPT 7: WHEN NOT TO USE MULTIPLE INHERITANCE
# ============================================================================
"""
⚠️ Multiple Inheritance Can Be Complex

Problems:
✗ Confusing MRO
✗ Hard to debug
✗ Maintenance nightmares
✗ Diamond problem confusion

BETTER ALTERNATIVES:

1. Composition (Preferred):
    class Car:
        def __init__(self):
            self.engine = Engine()
            self.wheels = Wheels()

2. Single inheritance + mixins (Careful):
    class SportsCar(Car, SportMixin):
        pass

3. Design patterns (Clean):
    - Decorator pattern
    - Strategy pattern
    - Observer pattern

Rule of Thumb:
- Use multiple inheritance only for mixins
- Prefer composition for complex relationships
- Keep MRO simple and predictable
"""


# ============================================================================
# KEY TAKEAWAYS FOR STEP 5
# ============================================================================
"""
✓ Multiple Inheritance: Class can inherit from multiple parents
✓ MRO: Python uses C3 Linearization to determine method order
✓ super(): Calls next class in MRO, not necessarily parent
✓ Mixin Pattern: Small classes providing specific features
✓ Diamond Problem: Python handles automatically with MRO
✓ Best Practice: Use sparingly, prefer composition

When to use:
✓ Mixin pattern for code reuse
✓ Combining orthogonal features
✓ Clear and simple MRO

When to avoid:
✗ Complex hierarchies
✗ Unclear relationships
✗ When composition would work

NEXT: Practice with exercises in 05_exercises.py
"""
