"""
🚀 GETTING STARTED - YOUR FIRST STEP
=====================================

Welcome! You're starting your OOP journey. Here's what to do NOW:
"""

# ============================================================================
# WHAT YOU'LL LEARN IN STEP 1
# ============================================================================
"""
By the end of this step, you'll understand:

1. CLASSES
   - What is a class? (Blueprint)
   - How to create a class?
   - Why do we need classes?

2. OBJECTS
   - What is an object? (Instance)
   - How to create an object from a class?
   - What's the difference between class and object?

3. INSTANCE VARIABLES
   - Variables that belong to specific objects
   - Each object has its own copy
   - Accessed with: object.variable_name

4. __init__() METHOD
   - Special method that runs when object is created
   - Used to initialize object data
   - Takes 'self' and other parameters

5. INSTANCE METHODS
   - Functions inside a class
   - Take 'self' as first parameter
   - Can access and modify object data

6. THE 'self' PARAMETER
   - Represents the object itself
   - Always first parameter in methods
   - Used to access object variables: self.name
"""


# ============================================================================
# YOUR LEARNING SCHEDULE FOR STEP 1
# ============================================================================
"""
Day 1-2: Read and Understand
├─ Open: 01_classes_objects_basics.py
├─ Read through all concepts
├─ Run each example and see output
├─ Modify examples to experiment
└─ Answer: "What is a class? What is self?"

Day 3-4: Practice Exercises
├─ Open: 01_exercises.py
├─ Complete Exercise 1 (Student class)
├─ Complete Exercise 2 (Book class)
├─ Complete Exercise 3 (Circle class)
├─ Complete Exercise 4 (Temperature class)
└─ Complete Exercise 5 (Rectangle class)

Day 5-6: More Practice
├─ Complete Exercise 6 (Person class)
├─ Complete Exercise 7 (ShoppingCart class)
├─ Complete Exercise 8 (Timer class)
├─ Complete Exercise 9 (MusicPlayer class)
└─ Complete Exercise 10 (Pet - Complex simulation)

Day 7: Review & Consolidate
├─ Review what you've learned
├─ Run all exercises again
├─ Try to modify exercises (make them harder)
└─ Mark STEP 1 as COMPLETE ✓

Total Time: 1 week (1-2 hours per day)
"""


# ============================================================================
# HOW TO LEARN EFFECTIVELY
# ============================================================================
"""
✅ DO THIS:

1. RUN THE CODE
   - Don't just read - actually run the examples
   - See what output it produces
   - Print statements help you understand

2. MODIFY THE CODE
   - Change variable names
   - Change values
   - Add new methods
   - Break it intentionally to learn

3. EXPERIMENT
   - Try adding new parameters
   - Try creating multiple objects
   - Check if both objects have independent data

4. UNDERSTAND THE WHY
   - Why do we use classes?
   - Why do we need __init__?
   - Why is self important?

5. TAKE NOTES
   - Write what you learned in your own words
   - Explain concepts to yourself
   - This helps memory

❌ DON'T DO THIS:

✗ Just read without running code
✗ Copy-paste without understanding
✗ Move forward without confidence
✗ Ignore error messages - read them!
✗ Skip exercises thinking "I understand"
"""


# ============================================================================
# STEP-BY-STEP INSTRUCTIONS TO START NOW
# ============================================================================
"""
STEP 1: Open the learning file
   → File: 01_classes_objects_basics.py
   → Open it in VS Code
   → Read from top to bottom

STEP 2: Run the examples
   → Highlight code blocks
   → Run them (Python terminal or debugger)
   → See what output they produce

STEP 3: Understand each concept
   For each section ask yourself:
   - What is this doing?
   - Why do we need this?
   - Can I explain it to someone else?

STEP 4: Try modifying the code
   - Change variable values
   - Add new parameters
   - Create new methods
   - Test what works/doesn't work

STEP 5: Open the exercises file
   → File: 01_exercises.py
   → Start with Exercise 1
   → Write your own code to solve it
   → Run it and test it

STEP 6: Check your understanding
   - Can you explain "class" to someone?
   - Can you explain "object" to someone?
   - Can you explain "self" to someone?
   - Can you create a simple class from scratch?

STEP 7: Move to next exercise
   → Only after completing and testing previous one
   → If stuck, look back at examples
   → Don't give up!
"""


# ============================================================================
# COMMON QUESTIONS YOU MIGHT HAVE
# ============================================================================
"""
Q: What's the difference between a class and an object?
A: Class = Blueprint, Object = Built from blueprint
   Class Animal → Object dog1 = Animal(), Object dog2 = Animal()

Q: Why do we need 'self'?
A: To refer to the specific object
   If dog1.bark() and dog2.bark() both call bark(), 'self' tells which dog

Q: What happens if I don't use __init__?
A: Object is created but won't have initial data
   You'd need to manually set variables: dog.name = "Buddy"

Q: Can I have multiple methods?
A: Yes! A class can have many methods
   class Dog: def bark(): ... def sit(): ... def play(): ...

Q: Can objects modify their own data?
A: Yes! Methods can change self.variable
   self.age += 1 increases the age

Q: What's the difference between self.age and age?
A: self.age = instance variable (belongs to object)
   age = local variable (only in that function)

Q: Can I create a class inside another class?
A: Yes, but usually not recommended for beginners
   Focus on simple, clean class design first
"""


# ============================================================================
# SUCCESS INDICATORS - HOW TO KNOW YOU'RE READY FOR STEP 2
# ============================================================================
"""
You're ready to move to STEP 2 when you can:

✓ Explain what a class is in your own words
✓ Explain what an object is in your own words
✓ Explain what __init__() does
✓ Explain what 'self' is
✓ Create a simple class from scratch
✓ Create objects from a class
✓ Write instance methods
✓ Access instance variables
✓ Complete all 10 exercises
✓ Modify exercises to make them harder
✓ Debug simple errors in your code

If you can do all of these → STEP 1 ✓ COMPLETE
"""


# ============================================================================
# LET'S START!
# ============================================================================
"""
Now:
1. Open: 01_classes_objects_basics.py
2. Read the first concept
3. Run the example code
4. Modify it
5. Continue to next concept

You've got this! 💪

Remember: OOP is like learning to see the world in terms of objects.
First, you learn what objects are (this step).
Then you learn how to organize them better (next steps).
"""
