"""
🚀 STEP 3: CLASS VARIABLES & METHODS - GET STARTED
===================================================

Congratulations on completing STEP 2! 🎉

Now you'll learn about variables and methods that belong to the CLASS
rather than to individual objects.
"""


# ============================================================================
# WHAT YOU'LL LEARN IN STEP 3
# ============================================================================
"""
By the end of this step, you'll understand:

1. CLASS VARIABLES
   - Variables shared by all objects
   - Track data across all instances
   - Example: total_employees, company_name

2. INSTANCE vs CLASS VARIABLES
   - When to use each
   - How they differ
   - Real-world examples

3. @classmethod DECORATOR
   - Methods that work with class data
   - Alternative constructors
   - Factory patterns

4. @staticmethod DECORATOR
   - Utility functions grouped with class
   - No access to self or cls
   - Pure calculations

5. WHEN TO USE EACH
   - Instance method: object-specific data
   - Class method: class-level operations
   - Static method: utility calculations

6. REAL-WORLD PATTERNS
   - Factory methods (create objects in special ways)
   - Tracking object counts and statistics
   - Shared configuration across instances
"""


# ============================================================================
# THE PROBLEM STEP 2 SOLVED, PROBLEM STEP 3 INTRODUCES
# ============================================================================
"""
STEP 1-2 (Objects & Encapsulation):
You learned to create and protect individual objects.

Problem: What if you need data SHARED across all objects?

Example (Bad way):
    class Student:
        def __init__(self, name):
            self.name = name
            self.total_students = 0  # Each object gets its own copy!
            self.total_students += 1  # Each has value 1!
    
    s1 = Student("Alice")
    s2 = Student("Bob")
    print(s1.total_students)  # 1 (not 2!)
    print(s2.total_students)  # 1 (not 2!)

STEP 3 (Class Variables & Methods):
Solve this by using CLASS VARIABLES and @classmethod!

Solution (Good way):
    class Student:
        total_students = 0  # Shared by all!
        
        def __init__(self, name):
            self.name = name
            Student.total_students += 1
    
    s1 = Student("Alice")
    s2 = Student("Bob")
    print(Student.total_students)  # 2 (shared counter!)
"""


# ============================================================================
# KEY CONCEPT 1: INSTANCE vs CLASS VARIABLES
# ============================================================================
"""
INSTANCE VARIABLES:
- Each object has its own copy
- Different value for each object
- Defined in __init__ with self.variable

    class Dog:
        def __init__(self, name):
            self.name = name  # INSTANCE variable
    
    dog1 = Dog("Buddy")
    dog2 = Dog("Max")
    print(dog1.name)  # "Buddy"
    print(dog2.name)  # "Max" (different!)

CLASS VARIABLES:
- Shared by all objects
- Same value for all objects
- Defined in class body (not in __init__)

    class Dog:
        species = "Canine"  # CLASS variable
        
        def __init__(self, name):
            self.name = name  # INSTANCE variable
    
    dog1 = Dog("Buddy")
    dog2 = Dog("Max")
    print(Dog.species)     # "Canine" (shared)
    print(dog1.species)    # "Canine" (same)
    print(dog2.species)    # "Canine" (same)

Use CLASS VARIABLES when:
✓ Data is shared by all objects
✓ Tracking statistics (count, total, etc.)
✓ Configuration that applies to all
✓ Constants that never change
"""


# ============================================================================
# KEY CONCEPT 2: @classmethod DECORATOR
# ============================================================================
"""
@classmethod:
- Method belongs to CLASS, not instance
- First parameter is 'cls' (not 'self')
- Can access/modify class variables
- Can create new instances

Syntax:
    @classmethod
    def method_name(cls):
        # cls refers to the class itself
        # Can access cls.class_variable
        # Can return cls(...) to create instances

When to use:
✓ Work with class variables
✓ Create "alternative constructors"
✓ Factory methods (create objects specially)
✓ Access class-level data

Example:
    class Date:
        @classmethod
        def today(cls):
            return cls(24, 4, 2026)
        
        @classmethod
        def from_string(cls, date_str):
            day, month, year = map(int, date_str.split("-"))
            return cls(day, month, year)
    
    # Create using classmethods
    d1 = Date.today()            # Alternative constructor
    d2 = Date.from_string("25-12-2025")

Difference:
    Instance Method:  obj.method()       - uses self
    Class Method:     Class.method()     - uses cls
    Static Method:    Class.method()     - uses neither
"""


# ============================================================================
# KEY CONCEPT 3: @staticmethod DECORATOR
# ============================================================================
"""
@staticmethod:
- Method that doesn't use class or instance data
- No 'self' or 'cls' parameter
- Pure utility function grouped with class
- Can be called on class or instance

When to use:
✓ Utility functions related to the class
✓ Math calculations for the class
✓ Helper functions that fit logically with the class
✓ Conversions, formatting, validation

Example:
    class Temperature:
        @staticmethod
        def celsius_to_fahrenheit(c):
            return (c * 9/5) + 32
        
        @staticmethod
        def is_boiling(c):
            return c >= 100
    
    # Call on class
    print(Temperature.celsius_to_fahrenheit(25))  # 77.0
    print(Temperature.is_boiling(50))              # False

Why use @staticmethod instead of just a function?
- Groups related functionality together
- Shows: "This belongs with the class"
- Better code organization
"""


# ============================================================================
# YOUR LEARNING SCHEDULE FOR STEP 3
# ============================================================================
"""
Day 1-2: Understand Concepts
├─ Open: 03_class_variables_methods.py
├─ Read CONCEPT 1: Instance vs Class Variables
├─ Read CONCEPT 2: Why use class variables?
├─ Read CONCEPT 3: @classmethod
├─ Read CONCEPT 4: @staticmethod
├─ Run each example and see output
└─ Answer: "When do I use @classmethod? @staticmethod?"

Day 3: Practice Exercises
├─ Exercise 1: Product inventory tracking
├─ Exercise 2: Car fleet management
├─ Exercise 3: Bank account statistics
├─ Exercise 4: Student tracking
├─ Exercise 5: Game library
└─ Complete at least 5 exercises

Day 4: More Exercises
├─ Exercise 6: Company employee system
├─ Exercise 7: Library book system
├─ Exercise 8: Restaurant menu
├─ Exercise 9: University department
└─ Exercise 10: Project management (hardest)

Total Time: 3-4 days (1-2 hours daily)
"""


# ============================================================================
# COMMON MISTAKES TO AVOID
# ============================================================================
"""
❌ MISTAKE 1: Forgetting to update class variable in __init__
    class Student:
        total = 0
        
        def __init__(self, name):
            self.name = name
            # WRONG: Forgot to increment total!
    
✅ CORRECT:
    class Student:
        total = 0
        
        def __init__(self, name):
            self.name = name
            Student.total += 1

---

❌ MISTAKE 2: Using 'self' in @classmethod
    @classmethod
    def method(self):  # WRONG! Should be cls
        pass
    
✅ CORRECT:
    @classmethod
    def method(cls):   # Use cls, not self
        return cls(...)

---

❌ MISTAKE 3: Using 'self' or 'cls' in @staticmethod
    @staticmethod
    def method(self):  # WRONG! No parameters!
        pass
    
✅ CORRECT:
    @staticmethod
    def method():      # No self or cls
        pass

---

❌ MISTAKE 4: Modifying class variable via instance
    # DON'T do this:
    obj.class_var = 5  # Creates INSTANCE variable!
    
✅ CORRECT:
    ClassName.class_var = 5  # Modify the class variable
    # OR in classmethod:
    cls.class_var = 5

---

❌ MISTAKE 5: Thinking staticmethod is the same as function
    # These are basically the same:
    @staticmethod
    def is_prime(n):
        return ...
    
    def is_prime(n):  # Plain function
        return ...
    
    # But @staticmethod:
    # 1. Groups it logically with class
    # 2. Can be called on instance or class
    # 3. Shows developer intent
"""


# ============================================================================
# HOW TO KNOW YOU UNDERSTAND STEP 3
# ============================================================================
"""
You understand STEP 3 when you can:

✓ Explain the difference between class and instance variables
✓ Explain when to use each type of variable
✓ Create a @classmethod with 'cls' parameter
✓ Create @staticmethod without self/cls
✓ Use @classmethod to access class variables
✓ Use @classmethod as alternative constructor
✓ Use @staticmethod for utility calculations
✓ Track counts across all objects using class variables
✓ Complete all 10 exercises
✓ Explain why staticmethod is better than global function

If you can do all of these → STEP 3 ✓ COMPLETE
"""


# ============================================================================
# STEP-BY-STEP TO START NOW
# ============================================================================
"""
STEP 1: Read 03_class_variables_methods.py
   → Start with CONCEPT 1 (Instance vs Class)
   → Read all 6 concepts carefully
   → Run the examples

STEP 2: Experiment with examples
   → Modify class variables
   → Create multiple objects
   → See how class variables are shared
   → Try calling @classmethod and @staticmethod

STEP 3: Open 03_exercises.py
   → Start with Exercise 1 (Product)
   → Create a class with:
     - CLASS VARIABLE for tracking
     - @classmethod to access class data
     - @staticmethod for utility
   → Test with examples

STEP 4: Continue with exercises
   → Exercise 2, 3, 4, etc.
   → Each gets more complex
   → Take your time

STEP 5: Review
   → Review all exercises
   → Try adding new features
   → Explain concepts to yourself
"""


# ============================================================================
# KEY TERMS TO REMEMBER
# ============================================================================
"""
CLASS VARIABLE: Shared by all objects, defined in class body

INSTANCE VARIABLE: Unique to each object, defined in __init__

@classmethod: Method that works with class variables, uses 'cls'

@staticmethod: Utility method, no self or cls

Alternative Constructor: Special @classmethod to create objects differently

Factory Method: @classmethod that creates objects in special ways

Decorator: @ symbol that modifies how a method works
"""


# ============================================================================
# QUICK DECISION GUIDE
# ============================================================================
"""
When defining a new method, ask:

Does it need INSTANCE data (self)?
├─ YES → Use INSTANCE METHOD (def method(self))
│
├─ NO: Does it need CLASS data (cls)?
│     ├─ YES → Use @classmethod (def method(cls))
│     │
│     ├─ NO: Is it a pure utility?
│           ├─ YES → Use @staticmethod (def method())
│           └─ NO → Might be just a function


When defining a new variable, ask:

Should each object have its OWN copy?
├─ YES → INSTANCE VARIABLE (self.var)
└─ NO: Should all objects SHARE it?
      └─ YES → CLASS VARIABLE (ClassName.var)
"""


# ============================================================================
# LET'S START STEP 3!
# ============================================================================
"""
Now:
1. Open: 03_class_variables_methods.py
2. Read the first 3 concepts
3. Run the examples
4. Modify them to experiment
5. Move to exercises

You're getting advanced! 💪

Step 3 is shorter than Steps 1-2, so you'll move fast.
Then Step 4 (Inheritance) is where the real power comes in!
"""
