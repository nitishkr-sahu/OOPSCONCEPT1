"""
STEP 6: POLYMORPHISM - COMPLETE GUIDE
======================================

What is Polymorphism?
- "Poly" = many, "morph" = form
- Ability to use objects of different types through the same interface
- Same method call, different behaviors for different objects

This is where OOP's real power shines!
"""

# ============================================================================
# CONCEPT 1: POLYMORPHISM THROUGH INHERITANCE
# ============================================================================

class Animal:
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class Bird(Animal):
    def speak(self):
        return "Chirp!"

# Polymorphism in action
animals = [Dog(), Cat(), Bird(), Animal()]
print("\n--- Polymorphism Example ---")
for animal in animals:
    print(f"{type(animal).__name__}: {animal.speak()}")


# ============================================================================
# CONCEPT 2: POLYMORPHIC FUNCTIONS
# ============================================================================
"""
Functions that work with any type following the interface
"""

def make_animal_speak(animal):
    """Works with ANY animal type"""
    return animal.speak()

def animal_concert(animals_list):
    """Polymorphic function - works with list of any animals"""
    for animal in animals_list:
        print(animal.speak())

print("\n--- Polymorphic Functions ---")
dog = Dog()
cat = Cat()
print(make_animal_speak(dog))
print(make_animal_speak(cat))


# ============================================================================
# CONCEPT 3: DUCK TYPING
# ============================================================================
"""
"If it walks like a duck and quacks like a duck, it's a duck"
Python doesn't care about type, only about interface
"""

class Quacker:
    def quack(self):
        return "Quack!"

class Person:
    def quack(self):
        return "I'm imitating a duck!"

def make_quack(obj):
    """Works with ANYTHING that has quack() method"""
    return obj.quack()

print("\n--- Duck Typing ---")
duck_obj = Quacker()
person_obj = Person()
print(make_quack(duck_obj))
print(make_quack(person_obj))


# ============================================================================
# CONCEPT 4: ABSTRACT BASE CLASSES (ABC)
# ============================================================================
"""
Enforce that subclasses implement certain methods
"""

from abc import ABC, abstractmethod

class Shape(ABC):  # Abstract base class
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side ** 2
    
    def perimeter(self):
        return 4 * self.side

# Polymorphic usage
shapes = [Circle(5), Square(4)]
print("\n--- Abstract Base Classes ---")
for shape in shapes:
    print(f"{type(shape).__name__} - Area: {shape.area():.2f}")


# ============================================================================
# KEY TAKEAWAYS FOR STEP 6
# ============================================================================
"""
✓ Polymorphism: Same interface, different implementations
✓ Duck Typing: Use objects with correct interface, ignore type
✓ ABC: Abstract base classes enforce contracts
✓ Flexibility: Code works with future subclasses
✓ Power: Write once, works with many types

NEXT: Exercises in 06_exercises.py
"""
