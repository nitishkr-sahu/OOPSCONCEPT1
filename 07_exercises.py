"""
STEP 7: EXERCISES - COMPOSITION vs INHERITANCE
================================================

Instructions:
- Decide when to use composition vs inheritance
- Refactor bad inheritance into good composition
- Build flexible systems using composition
- Complete all 10 exercises
"""

# EXERCISE 1-10: Composition vs Inheritance exercises
"""
EXERCISE 1: Car system
- Decide: Engine, Wheels, Transmission - should these be inherited or composed?
- Build Car using composition
- Car HAS-A Engine, Wheels, Transmission

EXERCISE 2: Employee system
- Manager IS-A Employee (inheritance OK)
- But Employee HAS-A Department (composition)
- Build correct model

EXERCISE 3: Game Character
- Character IS-A GameObject (inheritance OK)
- Character HAS-A Inventory, Skills, Equipment (composition)
- Build correct model

EXERCISE 4: Restaurant system
- Restaurant HAS-A Menu, Staff, Location (composition)
- NOT: Restaurant IS-A Menu/Staff
- Build correct model

EXERCISE 5: Bank Account
- SavingsAccount IS-A BankAccount (inheritance OK)
- BankAccount HAS-A Owner, InterestCalculator (composition)
- Build correct model

EXERCISE 6: Document system
- Document HAS-A Content, Metadata, Formatter
- Choose what to inherit vs compose

EXERCISE 7: Team system
- Team HAS-A Members, Manager, Budget
- Team IS-A Organization? (decide)
- Build model

EXERCISE 8: Library system
- Library HAS-A Books, Members, Shelves
- Book IS-A Item? Item IS-A Product? (decide)
- Build model

EXERCISE 9: Computer system
- Computer HAS-A CPU, RAM, GPU, Motherboard
- Should CPU be inherited or composed? Why?

EXERCISE 10: Refactor bad code
- Given bad inheritance hierarchy, convert to composition
- Make it more flexible and maintainable
"""

# Write solutions here:
