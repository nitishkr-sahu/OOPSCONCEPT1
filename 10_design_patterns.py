"""
STEP 10: DESIGN PATTERNS (OOP)
==============================

Design patterns are proven solutions to common software design problems.
They help you write flexible, reusable, and maintainable code.

We'll cover the most important OOP patterns in Python.
"""

# ============================================================================
# CONCEPT 1: SINGLETON PATTERN
# ============================================================================

class Singleton:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

# ============================================================================
# CONCEPT 2: FACTORY PATTERN
# ============================================================================

def animal_factory(type_):
    if type_ == "dog":
        return Dog()
    elif type_ == "cat":
        return Cat()
    else:
        return Animal()

class Animal:
    def speak(self):
        return "Some sound"
class Dog(Animal):
    def speak(self):
        return "Woof!"
class Cat(Animal):
    def speak(self):
        return "Meow!"

# ============================================================================
# CONCEPT 3: OBSERVER PATTERN
# ============================================================================

class Subject:
    def __init__(self):
        self._observers = []
    def attach(self, observer):
        self._observers.append(observer)
    def notify(self, message):
        for obs in self._observers:
            obs.update(message)

class Observer:
    def update(self, message):
        print(f"Received: {message}")

# ============================================================================
# CONCEPT 4: STRATEGY PATTERN
# ============================================================================

class SortStrategy:
    def sort(self, data):
        pass
class BubbleSort(SortStrategy):
    def sort(self, data):
        return sorted(data)
class QuickSort(SortStrategy):
    def sort(self, data):
        return sorted(data, reverse=True)

class Sorter:
    def __init__(self, strategy):
        self.strategy = strategy
    def sort(self, data):
        return self.strategy.sort(data)

# ============================================================================
# CONCEPT 5: DECORATOR PATTERN
# ============================================================================

def bold_decorator(func):
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"
    return wrapper

@bold_decorator
def greet(name):
    return f"Hello, {name}!"

# ============================================================================
# CONCEPT 6: BUILDER PATTERN
# ============================================================================

class PizzaBuilder:
    def __init__(self):
        self.toppings = []
    def add_cheese(self):
        self.toppings.append("cheese")
        return self
    def add_pepperoni(self):
        self.toppings.append("pepperoni")
        return self
    def build(self):
        return f"Pizza with {', '.join(self.toppings)}"

pizza = PizzaBuilder().add_cheese().add_pepperoni().build()
print(pizza)

# ============================================================================
# KEY TAKEAWAYS
# ============================================================================
"""
✓ Design patterns solve common problems
✓ Singleton: Only one instance
✓ Factory: Create objects flexibly
✓ Observer: Notify many objects
✓ Strategy: Swap algorithms at runtime
✓ Decorator: Add behavior dynamically
✓ Builder: Step-by-step object creation

NEXT: Exercises in 10_exercises.py
"""
