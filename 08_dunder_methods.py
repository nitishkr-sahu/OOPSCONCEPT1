"""
STEP 8: DUNDER METHODS (MAGIC METHODS)
=======================================

Dunder = Double UNDERscore (__method__)
These are special methods that define how objects behave
They let you use Python syntax with your objects!
"""

# ============================================================================
# CONCEPT 1: __init__, __del__, __str__, __repr__
# ============================================================================

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"Person: {self.name}, {self.age} years old"
    
    def __repr__(self):
        return f"Person('{self.name}', {self.age})"
    
    def __del__(self):
        print(f"Person {self.name} deleted")

p = Person("Alice", 30)
print(str(p))  # __str__
print(repr(p)) # __repr__


# ============================================================================
# CONCEPT 2: COMPARISON DUNDER METHODS
# ============================================================================

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def __eq__(self, other):
        return self.price == other.price
    
    def __lt__(self, other):
        return self.price < other.price
    
    def __le__(self, other):
        return self.price <= other.price
    
    def __gt__(self, other):
        return self.price > other.price
    
    def __ge__(self, other):
        return self.price >= other.price
    
    def __ne__(self, other):
        return self.price != other.price

prod1 = Product("Laptop", 1000)
prod2 = Product("Mouse", 20)
print(f"\nLaptop == Mouse: {prod1 == prod2}")
print(f"Mouse < Laptop: {prod2 < prod1}")
print(f"Laptop > Mouse: {prod1 > prod2}")


# ============================================================================
# CONCEPT 3: ARITHMETIC DUNDER METHODS
# ============================================================================

class Money:
    def __init__(self, amount):
        self.amount = amount
    
    def __add__(self, other):
        return Money(self.amount + other.amount)
    
    def __sub__(self, other):
        return Money(self.amount - other.amount)
    
    def __mul__(self, factor):
        return Money(self.amount * factor)
    
    def __truediv__(self, factor):
        return Money(self.amount / factor)
    
    def __str__(self):
        return f"${self.amount:.2f}"

m1 = Money(100)
m2 = Money(50)
print(f"\n{m1} + {m2} = {m1 + m2}")
print(f"{m1} - {m2} = {m1 - m2}")
print(f"{m1} * 2 = {m1 * 2}")


# ============================================================================
# CONCEPT 4: CONTAINER DUNDER METHODS
# ============================================================================

class Inventory:
    def __init__(self):
        self.items = []
    
    def __len__(self):
        return len(self.items)
    
    def __getitem__(self, index):
        return self.items[index]
    
    def __setitem__(self, index, value):
        self.items[index] = value
    
    def __contains__(self, item):
        return item in self.items
    
    def add(self, item):
        self.items.append(item)

inv = Inventory()
inv.add("Sword")
inv.add("Shield")
print(f"\nInventory length: {len(inv)}")
print(f"First item: {inv[0]}")
print(f"'Sword' in inventory: {'Sword' in inv}")


# ============================================================================
# CONCEPT 5: CALLABLE DUNDER METHOD
# ============================================================================

class Calculator:
    def __init__(self, multiplier):
        self.multiplier = multiplier
    
    def __call__(self, x):
        return x * self.multiplier

calc = Calculator(5)
print(f"\ncalc(10) = {calc(10)}")  # Using __call__


# ============================================================================
# CONCEPT 6: ATTRIBUTE ACCESS DUNDER METHODS
# ============================================================================

class SmartDict:
    def __init__(self):
        self.data = {}
    
    def __getattr__(self, name):
        return self.data.get(name, "Not found")
    
    def __setattr__(self, name, value):
        if name == 'data':
            super().__setattr__(name, value)
        else:
            self.data[name] = value
    
    def __delattr__(self, name):
        if name in self.data:
            del self.data[name]

sd = SmartDict()
sd.name = "Alice"
print(f"\nsd.name = {sd.name}")
print(f"sd.age = {sd.age}")
