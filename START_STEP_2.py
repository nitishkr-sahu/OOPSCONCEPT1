"""
🚀 STEP 2: ENCAPSULATION - GET STARTED
=======================================

Congratulations on completing STEP 1! 🎉

Now you'll learn about ENCAPSULATION - the art of hiding and protecting data.
This is what separates good OOP code from messy code.
"""


# ============================================================================
# WHAT YOU'LL LEARN IN STEP 2
# ============================================================================
"""
By the end of this step, you'll understand:

1. DATA HIDING
   - Why hide data?
   - Public vs Private attributes
   - The underscore convention

2. THE @property DECORATOR
   - What is a property?
   - How does it work?
   - Why use it instead of getters/setters?

3. PROPERTY SETTERS
   - @property.setter for validation
   - Ensuring data integrity
   - Custom validation logic

4. PROPERTY DELETERS
   - @property.deleter for cleanup
   - When to use deletion

5. REAL-WORLD PATTERNS
   - Bank accounts with validation
   - User authentication with passwords
   - Product inventory management
   - Temperature conversion with properties

6. WHEN TO ENCAPSULATE
   - What needs protection?
   - What can stay public?
   - Avoiding over-engineering
"""


# ============================================================================
# PROBLEM STEP 1 SOLVED, PROBLEM STEP 2 INTRODUCES
# ============================================================================
"""
STEP 1 (Classes & Objects):
You learned to bundle data + methods into a class.

Problem: Objects can be misused!

Example (Bad):
    account = BankAccount()
    account.balance = -5000  # Oops! Negative balance!
    account.balance = 9999999999999  # Oops! Unrealistic!

STEP 2 (Encapsulation):
Solve this by controlling who can access and modify data!

Solution (Good):
    account = BankAccount()
    account.balance = -5000  # ValueError: Balance cannot be negative!
    account.deposit(500)      # Safe, validated method
"""


# ============================================================================
# KEY CONCEPT: PUBLIC vs PRIVATE vs PROTECTED
# ============================================================================
"""
Three levels of access in Python:

1. PUBLIC (no underscore)
   self.name = "John"
   - Can be accessed/modified from anywhere
   - No protection at all
   - Use for simple data

2. PROTECTED (single underscore)
   self._internal = 100
   - Convention: "Don't use outside the class"
   - Still accessible, but signals caution
   - Python doesn't enforce it

3. PRIVATE (double underscore)
   self.__secret = 42
   - Difficult to access from outside
   - Python "name mangles" it
   - Use for sensitive data
   - name-mangling: __secret becomes _ClassName__secret

Python Philosophy: "We're all consenting adults"
- Python trusts developers
- Conventions matter more than enforcement
- Focus on clarity and good design
"""


# ============================================================================
# KEY CONCEPT: @property DECORATOR
# ============================================================================
"""
The @property decorator is PYTHON MAGIC that lets you:
- Access methods like attributes (no parentheses!)
- Still validate and control access
- Cleaner, more readable code

Before @property (verbose):
    account.get_balance()      # Looks like a method call
    account.set_balance(1000)  # Ugly!

After @property (clean):
    account.balance            # Looks like an attribute!
    account.balance = 1000     # Still validated!

How it works:

    class BankAccount:
        def __init__(self):
            self.__balance = 0
        
        @property
        def balance(self):
            """Getter - called when you READ: account.balance"""
            return self.__balance
        
        @balance.setter
        def balance(self, value):
            """Setter - called when you WRITE: account.balance = 1000"""
            if value < 0:
                raise ValueError("Balance cannot be negative!")
            self.__balance = value

Then you use it like:
    print(account.balance)     # Calls the getter
    account.balance = 500      # Calls the setter with validation
"""


# ============================================================================
# WHY ENCAPSULATION MATTERS
# ============================================================================
"""
Real-World Example: Bank Account

Without Encapsulation (Bad):
    class BankAccount:
        def __init__(self):
            self.balance = 0
    
    account = BankAccount()
    account.balance = -9999  # DISASTER! Negative balance!

With Encapsulation (Good):
    class BankAccount:
        def __init__(self):
            self.__balance = 0
        
        @property
        def balance(self):
            return self.__balance
        
        @balance.setter
        def balance(self, value):
            if value < 0:
                raise ValueError("Balance cannot be negative!")
            self.__balance = value
    
    account = BankAccount()
    account.balance = -9999  # ValueError! Protected!

Benefits:
✓ Data stays valid
✓ Easy to debug (all changes go through setter)
✓ Easy to add logging/validation later
✓ Users can't break your class accidentally
"""


# ============================================================================
# YOUR LEARNING SCHEDULE FOR STEP 2
# ============================================================================
"""
Day 1-2: Read and Understand
├─ Open: 02_encapsulation.py
├─ Read CONCEPT 1: Public/Private/Protected
├─ Read CONCEPT 2: Getters/Setters (traditional)
├─ Read CONCEPT 3: @property decorator
├─ Run each example and see output
├─ Modify examples to experiment
└─ Answer: "Why hide data? How does @property work?"

Day 3-4: Practice Basic Exercises
├─ Exercise 1: Person with age validation
├─ Exercise 2: Email with format validation
├─ Exercise 3: BankAccount with validation
├─ Exercise 4: User with password protection
└─ Exercise 5: Product with pricing

Day 5-6: Practice Advanced Exercises
├─ Exercise 6: Temperature with unit conversion
├─ Exercise 7: Student with grade tracking
├─ Exercise 8: Wallet with transaction limit
├─ Exercise 9: Book with progress tracking
└─ Exercise 10: GameCharacter (complex)

Day 7: Review & Consolidate
├─ Review what you've learned
├─ Run all exercises again
├─ Try to add features to exercises
└─ Mark STEP 2 as COMPLETE ✓

Total Time: 1 week (1-2 hours per day)
"""


# ============================================================================
# COMMON MISTAKES TO AVOID
# ============================================================================
"""
❌ MISTAKE 1: Forgetting validation in setter
    @balance.setter
    def balance(self, value):
        self.__balance = value  # WRONG! No validation!
    
✅ CORRECT:
    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance must be positive!")
        self.__balance = value

---

❌ MISTAKE 2: Trying to access private from outside
    account = BankAccount()
    print(account.__balance)  # AttributeError!
    
✅ CORRECT:
    print(account.balance)  # Use the @property getter

---

❌ MISTAKE 3: Over-encapsulating simple data
    # For a simple name that never needs validation:
    self.__name = name  # Overkill!
    
✅ CORRECT:
    self.name = name  # Simple public attribute is fine

---

❌ MISTAKE 4: Using @property for everything
    # Don't do this:
    @property
    def get_name(self):
        return self.name
    
✅ CORRECT:
    # Either use public attribute: self.name
    # Or use @property without "get_": @property def name(self): ...

---

❌ MISTAKE 5: Forgetting @property.setter decorator
    @property
    def age(self):
        return self.__age
    
    def age(self, value):  # WRONG! Forgot @age.setter!
        self.__age = value
    
✅ CORRECT:
    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, value):
        self.__age = value
"""


# ============================================================================
# HOW TO KNOW YOU UNDERSTAND STEP 2
# ============================================================================
"""
You understand STEP 2 when you can:

✓ Explain why data hiding matters
✓ Explain the difference between public, protected, private
✓ Create a @property with getter and setter
✓ Add validation in property setters
✓ Use @property.deleter when needed
✓ Create computed properties (no setter)
✓ Make certain attributes read-only
✓ Return copies of mutable objects (instead of originals)
✓ Handle multiple validation rules
✓ Complete all 10 exercises without help

If you can do all of these → STEP 2 ✓ COMPLETE
"""


# ============================================================================
# STEP-BY-STEP TO START NOW
# ============================================================================
"""
STEP 1: Open 02_encapsulation.py
   → Read CONCEPT 1: Public/Private/Protected
   → Understand the difference
   → Run the examples

STEP 2: Read CONCEPT 3: @property
   → Understand how it works
   → See the before/after comparison
   → Run the examples

STEP 3: Modify the examples
   → Change validation rules
   → Add new features
   → Test edge cases

STEP 4: Open 02_exercises.py
   → Start with Exercise 1 (Person)
   → Create a class with validation
   → Test with the examples

STEP 5: Continue exercises
   → Exercise 2, 3, 4, etc.
   → Each one gets progressively harder
   → Take your time, understand deeply

STEP 6: Review and consolidate
   → Review all exercises
   → Try adding new features
   → Explain concepts to yourself

STEP 7: Mark complete
   → Update roadmap ✓
   → Move to STEP 3
"""


# ============================================================================
# KEY TERMS TO REMEMBER
# ============================================================================
"""
ENCAPSULATION: Bundling data + methods, hiding internals

PRIVATE: Double underscore (__), name-mangled, hidden from outside

PROTECTED: Single underscore (_), convention to avoid access

PUBLIC: No underscore, accessible from anywhere

@property: Decorator making methods look like attributes

GETTER: Method that returns a value

SETTER: Method that validates and sets a value

VALIDATION: Checking if data is valid before storing

DATA INTEGRITY: Keeping data in valid, consistent state

LAZILY EVALUATED: Computed only when needed (like @property)
"""


# ============================================================================
# LET'S START STEP 2!
# ============================================================================
"""
Now:
1. Open: 02_encapsulation.py
2. Read the first 3 concepts carefully
3. Run the example code
4. Modify it to experiment
5. Move to exercises

You're building solid OOP foundations! 💪

Remember: Encapsulation is about trust and protection.
You protect your data so users can't accidentally break it.
"""
