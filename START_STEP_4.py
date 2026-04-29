"""
🚀 STEP 4: INHERITANCE - GET STARTED
====================================

Congratulations on completing STEP 3! 🎉

Now you'll learn about INHERITANCE - one of the most powerful
features of Object-Oriented Programming.
"""


# ============================================================================
# WHAT YOU'LL LEARN IN STEP 4
# ============================================================================
"""
By the end of this step, you'll understand:

1. INHERITANCE CONCEPT
   - Creating parent and child classes
   - "IS-A" relationships
   - Hierarchies

2. CLASS HIERARCHY
   - Parent class (superclass)
   - Child class (subclass)
   - Extending functionality

3. THE super() FUNCTION
   - Call parent's __init__()
   - Call parent's methods
   - Avoid code duplication

4. METHOD OVERRIDING
   - Child class changes parent method
   - Same name, different behavior
   - Customization per child

5. POLYMORPHISM
   - Use different types uniformly
   - Same method, different results
   - THE POWER OF INHERITANCE

6. REAL-WORLD EXAMPLES
   - Employee hierarchies
   - Animal classifications
   - Shape types
   - Game characters
"""


# ============================================================================
# THE PROBLEM STEPS 1-3 SOLVED, PROBLEM STEP 4 INTRODUCES
# ============================================================================
"""
STEPS 1-3 (Objects, Encapsulation, Class Variables):
You learned to create individual classes with their own methods and data.

Problem: What if many classes share common code?

Example (Lots of Repetition):
    class Dog:
        def __init__(self, name, age):
            self.name = name
            self.age = age
        def speak(self):
            return f"{self.name} barks"
        def eat(self, food):
            return f"{self.name} is eating {food}"
    
    class Cat:
        def __init__(self, name, age):
            self.name = name          # DUPLICATE!
            self.age = age            # DUPLICATE!
        def speak(self):
            return f"{self.name} meows"
        def eat(self, food):
            return f"{self.name} is eating {food}"  # DUPLICATE!
    
    # SO MUCH REPETITION! 😢

STEP 4 (Inheritance):
Solve this by creating a parent class and letting children inherit!

Solution (Clean):
    class Animal:  # Parent class
        def __init__(self, name, age):
            self.name = name
            self.age = age
        def eat(self, food):
            return f"{self.name} is eating {food}"
    
    class Dog(Animal):  # Child inherits from Animal
        def speak(self):
            return f"{self.name} barks"
    
    class Cat(Animal):  # Child inherits from Animal
        def speak(self):
            return f"{self.name} meows"
    
    # No repetition! 😊
"""


# ============================================================================
# KEY CONCEPT: INHERITANCE BASICS
# ============================================================================
"""
INHERITANCE:
- Creating new classes from existing classes
- Child class inherits all attributes and methods from parent
- Child can add NEW attributes and methods
- Child can OVERRIDE parent's methods

Syntax:
    class Parent:
        def __init__(self):
            pass
    
    class Child(Parent):  # Child inherits from Parent
        pass

"IS-A" Relationship:
- Dog "IS-A" Animal
- Car "IS-A" Vehicle
- Manager "IS-A" Employee
- Circle "IS-A" Shape

Benefits:
✓ Code reuse - write common code once
✓ Organization - logical hierarchy
✓ Extensibility - easy to add new types
✓ Maintenance - change parent, affects all children
✓ Polymorphism - use different types the same way
"""


# ============================================================================
# KEY CONCEPT: super() FUNCTION
# ============================================================================
"""
super():
- Lets child access parent's methods and __init__()
- Avoids code duplication
- Maintains DRY principle (Don't Repeat Yourself)

Example:
    class Animal:
        def __init__(self, name, age):
            self.name = name
            self.age = age
    
    class Dog(Animal):
        def __init__(self, name, age, breed):
            super().__init__(name, age)  # Call parent's __init__
            self.breed = breed  # Add dog-specific attribute

How super() works:
- super() returns a proxy object representing parent class
- super().__init__() calls parent's __init__()
- super().method() calls parent's method()

Why use super()?
✓ Doesn't repeat code
✓ If parent's __init__() changes, automatically updated
✓ Maintains proper initialization chain
"""


# ============================================================================
# KEY CONCEPT: METHOD OVERRIDING
# ============================================================================
"""
METHOD OVERRIDING:
- Child class defines method with same name as parent
- Child's version REPLACES (overrides) parent's version
- Used to customize behavior for specific child

Example:
    class Animal:
        def speak(self):
            return "Some sound"
    
    class Dog(Animal):
        def speak(self):  # Override parent's method
            return "Woof!"
    
    class Cat(Animal):
        def speak(self):  # Different override
            return "Meow!"
    
    dog = Dog()
    cat = Cat()
    print(dog.speak())  # Woof! (Dog's version)
    print(cat.speak())  # Meow! (Cat's version)

When to override:
✓ Child needs different behavior
✓ Child specializes parent's generic method
✓ Child provides specific implementation
"""


# ============================================================================
# KEY CONCEPT: POLYMORPHISM
# ============================================================================
"""
POLYMORPHISM = "Many Forms"
- Ability to use different types through same interface
- Call same method on different objects, get different results
- THE REAL POWER OF INHERITANCE!

Example:
    animals = [Dog("Buddy"), Cat("Whiskers"), Bird("Tweety")]
    
    # Same method call, different results!
    for animal in animals:
        print(animal.speak())
    
    # Output:
    # Woof!
    # Meow!
    # Chirp!

Polymorphism enables:
✓ Flexible code that works with multiple types
✓ Easy to add new types without changing existing code
✓ Code that uses parent type works with child types
"""


# ============================================================================
# YOUR LEARNING SCHEDULE FOR STEP 4
# ============================================================================
"""
Day 1-2: Understand Inheritance
├─ Open: 04_inheritance.py
├─ Read CONCEPT 1: Basic syntax
├─ Read CONCEPT 2: Extending child class
├─ Read CONCEPT 3: super() function
├─ Read CONCEPT 4: Method overriding
├─ Read CONCEPT 5: Polymorphism
├─ Run each example and see output
└─ Answer: "How does super() work? What is polymorphism?"

Day 3: Practice Exercises 1-5
├─ Exercise 1: Vehicle hierarchy
├─ Exercise 2: Employee hierarchy
├─ Exercise 3: Bank account hierarchy
├─ Exercise 4: Animal hierarchy
├─ Exercise 5: Student hierarchy
└─ Complete all 5

Day 4: Practice Exercises 6-10
├─ Exercise 6: Shape hierarchy
├─ Exercise 7: Food/Dish hierarchy
├─ Exercise 8: Device hierarchy
├─ Exercise 9: Game character hierarchy
├─ Exercise 10: Company/Employee hierarchy (hardest)
└─ Complete all 5

Total Time: 4-5 days (1-2 hours daily)
"""


# ============================================================================
# COMMON MISTAKES TO AVOID
# ============================================================================
"""
❌ MISTAKE 1: Forgetting to call super().__init__()
    class Dog(Animal):
        def __init__(self, name, age, breed):
            self.breed = breed  # WRONG! Parent not initialized!
    
✅ CORRECT:
    class Dog(Animal):
        def __init__(self, name, age, breed):
            super().__init__(name, age)  # Initialize parent first
            self.breed = breed

---

❌ MISTAKE 2: Wrong parameter signature in override
    class Animal:
        def speak(self):
            pass
    
    class Dog(Animal):
        def speak(self, volume):  # WRONG! Different signature!
            pass
    
✅ CORRECT:
    class Dog(Animal):
        def speak(self):  # Same signature as parent
            return "Woof!"

---

❌ MISTAKE 3: Not using super() when you need parent behavior
    class Animal:
        def describe(self):
            return f"I'm a {self.species}"
    
    class Dog(Animal):
        def describe(self):
            return f"Woof! I'm a dog"  # Lost parent's description!
    
✅ CORRECT:
    class Dog(Animal):
        def describe(self):
            parent_desc = super().describe()
            return f"Woof! {parent_desc}"  # Extend parent's behavior

---

❌ MISTAKE 4: Over-complicating inheritance hierarchy
    # DON'T create deep unnecessary hierarchies:
    Animal → Dog → ShetlandSheepdog → MaleShetlandSheepdog
    
✅ CORRECT:
    # Keep it simple and logical:
    Animal → Dog
    # Then use attributes for specific details

---

❌ MISTAKE 5: Creating child with same attributes as parent
    class Animal:
        def __init__(self, name):
            self.name = name
    
    class Dog(Animal):
        def __init__(self, name, breed):
            self.name = name  # WRONG! Duplicate!
            self.breed = breed
    
✅ CORRECT:
    class Dog(Animal):
        def __init__(self, name, breed):
            super().__init__(name)  # Use parent's __init__
            self.breed = breed
"""


# ============================================================================
# HOW TO KNOW YOU UNDERSTAND STEP 4
# ============================================================================
"""
You understand STEP 4 when you can:

✓ Explain what inheritance is and why we need it
✓ Explain the difference between parent and child class
✓ Create a child class that inherits from parent
✓ Use super() to call parent's __init__()
✓ Override parent methods in child
✓ Explain polymorphism
✓ Use polymorphism effectively (same method, different results)
✓ Use isinstance() to check class relationships
✓ Complete all 10 exercises
✓ Explain "IS-A" relationships in real examples

If you can do all of these → STEP 4 ✓ COMPLETE
"""


# ============================================================================
# STEP-BY-STEP TO START NOW
# ============================================================================
"""
STEP 1: Read 04_inheritance.py
   → Start with CONCEPT 1 (Basic syntax)
   → Read all 8 concepts carefully
   → Pay special attention to CONCEPT 3 (super())
   → Run the examples
   → Modify examples to experiment

STEP 2: Understand Polymorphism
   → Read CONCEPT 5 carefully
   → Run the example with multiple animals
   → See how same method works differently
   → This is the "AHA!" moment for inheritance

STEP 3: Open 04_exercises.py
   → Start with Exercise 1 (Vehicle)
   → Create parent class with common code
   → Create child classes that specialize
   → Use super() in __init__()
   → Test with examples

STEP 4: Continue with exercises
   → Exercise 2, 3, 4, etc.
   → Each gets more complex
   → Pay attention to method overriding
   → Test polymorphism

STEP 5: Complete Exercise 10 (hardest)
   → Multiple related classes
   → Full hierarchies
   → Combines everything

STEP 6: Review
   → Review all exercises
   → Try adding new child classes
   → Explain hierarchies to yourself
"""


# ============================================================================
# KEY TERMS TO REMEMBER
# ============================================================================
"""
INHERITANCE: Child class inherits from parent class

PARENT CLASS (Superclass): Base class being inherited from

CHILD CLASS (Subclass): Class that inherits from parent

super(): Function to access parent class methods

METHOD OVERRIDING: Child redefines parent's method

POLYMORPHISM: Using different types through same interface

HIERARCHICAL STRUCTURE: Parent → Child → Grandchild

EXTENSION: Child adds to parent's functionality

SPECIALIZATION: Child customizes parent's behavior

IS-A RELATIONSHIP: Child "is a" type of parent
"""


# ============================================================================
# VISUAL GUIDE: INHERITANCE HIERARCHY
# ============================================================================
"""
Example: Vehicle System

        Vehicle (Parent)
       /    |    \\
      /     |     \\
    Car   Truck  Motorcycle  ← Children (inherit from Vehicle)
   /  \\
Sedan SUV  ← Grandchildren (optional - inherit from Car)

All inherit from Vehicle:
- __init__(brand, model)
- describe()
- max_speed()

Each specializes:
- Car overrides max_speed() with different value
- Truck has cargo_capacity
- Motorcycle has has_sidecar

Usage:
    vehicles = [
        Car("Toyota", "Camry"),
        Truck("Ford", "F150"),
        Motorcycle("Harley", "Street 750")
    ]
    
    for vehicle in vehicles:
        print(vehicle.describe())  # Each shows different info
        print(vehicle.max_speed()) # Each has different speed
"""


# ============================================================================
# LET'S START STEP 4!
# ============================================================================
"""
Now:
1. Open: 04_inheritance.py
2. Read the first 3 concepts carefully
3. Pay special attention to super() usage
4. Run the examples
5. Modify them to experiment
6. Move to exercises

This is where OOP gets REALLY powerful! 💪

Inheritance lets you write less code, organize better,
and build flexible, extensible systems.

You're becoming an OOP master! 🎓
"""
