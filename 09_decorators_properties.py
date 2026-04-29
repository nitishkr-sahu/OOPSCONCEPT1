"""
STEP 9: DECORATORS & ADVANCED PROPERTIES
========================================

Decorators: Functions that modify other functions/classes
- Add extra behavior (logging, timing, validation)
- Syntax: @decorator_name

Properties: Control attribute access with @property
- Custom getters, setters, deleters
"""

# ============================================================================
# CONCEPT 1: FUNCTION DECORATORS
# ============================================================================

# def log_function(func):
#     def wrapper(*args, **kwargs):
#         print(f"Calling {func.__name__} with {args}, {kwargs}")
#         result = func(*args, **kwargs)
#         print(f"{func.__name__} returned {result}")
#         return result
#     return wrapper

# @log_function
# def add(a, b):
#     return a + b

# print(add(2, 3))
def log_function(func):
    # func is the function we are decorating
    def wrapper(*args, **kwargs):
        # this wrapper fun run before the original function
        print("function is about to be called")
        result = func(*args, **kwargs)
        # this runs after the original function
        print("function has finished")
        return result
    return wrapper








# ============================================================================
# CONCEPT 2: CLASS DECORATORS
# ============================================================================

def singleton(cls):
    instances = {}
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class Database:
    def __init__(self):
        print("Database created!")

# Only one instance will be created
print(Database() is Database())

# ============================================================================
# CONCEPT 3: PROPERTY DECORATORS
# ============================================================================

class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32

# ============================================================================
# CONCEPT 4: ADVANCED PROPERTY USAGE
# ============================================================================

class Person:
    def __init__(self, name):
        self._name = name
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value
    
    @name.deleter
    def name(self):
        print("Name deleted!")
        self._name = None

# ============================================================================
# CONCEPT 5: CHAINING DECORATORS
# ============================================================================

def uppercase(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return str(result).upper()
    return wrapper

@log_function
@uppercase
def greet(name):
    return f"Hello, {name}!"

print(greet("world"))

# ============================================================================
# KEY TAKEAWAYS
# ============================================================================
"""
✓ Decorators add reusable behavior
✓ Properties control attribute access
✓ Use @property, @setter, @deleter for clean code
✓ Decorators can be chained
✓ Class decorators modify class creation

NEXT: Exercises in 09_exercises.py
"""
