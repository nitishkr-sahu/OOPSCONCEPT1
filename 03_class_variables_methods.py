"""
STEP 3: CLASS VARIABLES & METHODS
===================================

What You'll Learn:
- Instance vs Class Variables
- @classmethod decorator
- @staticmethod decorator
- When to use each one
- Real-world patterns

This step teaches you about variables and methods that belong to the CLASS
rather than to individual objects.
"""

# ============================================================================
# CONCEPT 1: INSTANCE VARIABLES vs CLASS VARIABLES
# ============================================================================
"""
INSTANCE VARIABLES:
- Belong to specific objects
- Each object has its own copy
- Defined in __init__()
- Accessed via: self.variable
- Example: dog1.name = "Buddy", dog2.name = "Max"

CLASS VARIABLES:
- Belong to the class itself
- Shared by all objects
- Defined outside __init__()
- Accessed via: self.variable or ClassName.variable
- Example: Dog.species = "Canine" (same for all dogs)

Visual:
    class Dog:
        species = "Canine"          # CLASS variable (shared by all)
        
        def __init__(self, name):
            self.name = name        # INSTANCE variable (unique to each)

    dog1 = Dog("Buddy")
    dog2 = Dog("Max")
    
    print(dog1.name)                # "Buddy" (unique)
    print(dog2.name)                # "Max" (unique)
    print(Dog.species)              # "Canine" (shared)
    print(dog1.species)             # "Canine" (can access via object)
    print(dog2.species)             # "Canine" (can access via object)
"""

# Example: Student class
class Student:
    school_name = "St. John's University"  # CLASS variable - shared by all
    student_count = 0                       # Tracks total students
    
    def __init__(self, name, grade):
        self.name = name                    # INSTANCE variable - unique to each
        self.grade = grade                  # INSTANCE variable
        Student.student_count += 1          # Increment shared counter

# Creating students
student1 = Student("Alice", "A")
student2 = Student("Bob", "B")
student3 = Student("Charlie", "A")

print("\n--- Instance vs Class Variables ---")
print(f"Student 1 name: {student1.name}")           # Alice (unique)
print(f"Student 2 name: {student2.name}")           # Bob (unique)
print(f"School name: {Student.school_name}")        # St. John's University (shared)
print(f"Total students: {Student.student_count}")   # 3 (shared counter)


# ============================================================================
# CONCEPT 2: WHY USE CLASS VARIABLES?
# ============================================================================
"""
Use Cases:
1. COUNT INSTANCES
   - How many objects of this class exist?
   - Example: Student.student_count

2. SHARED CONFIGURATION
   - Settings that apply to all objects
   - Example: Game.max_players = 4

3. CONSTANTS
   - Values that never change
   - Example: Circle.PI = 3.14159

4. LOOKUP TABLES / REGISTRIES
   - Dictionary of all instances
   - Example: User.all_users = {}

Real Example: Bank System
"""

class Bank:
    total_accounts = 0
    total_deposits = 0
    interest_rate = 0.05  # 5% interest for all accounts
    
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
        Bank.total_accounts += 1
        Bank.total_deposits += balance
    
    def deposit(self, amount):
        self.balance += amount
        Bank.total_deposits += amount
    
    @classmethod
    def get_statistics(cls):
        return f"Total accounts: {cls.total_accounts}, Total deposits: ${cls.total_deposits}"

account1 = Bank("Alice", 1000)
account2 = Bank("Bob", 2000)
account1.deposit(500)

print("\n--- Class Variables in Banking ---")
print(Bank.get_statistics())  # Total accounts: 2, Total deposits: 3500


# ============================================================================
# CONCEPT 3: @classmethod DECORATOR
# ============================================================================
"""
@classmethod:
- Method that belongs to the CLASS, not instance
- First parameter is 'cls' (not 'self')
- Can access/modify CLASS variables
- Can't access INSTANCE variables directly
- Called on: ClassName.method() or instance.method()

When to use:
✓ Create alternative constructors
✓ Work with class variables
✓ Factory methods (create objects in special ways)
✓ Access class-level data

Syntax:
    @classmethod
    def method_name(cls, parameters):
        # cls refers to the class itself
        # Can access cls.class_variable
        # Can create instances: return cls(...)
"""

# Example: Date class with factory method
class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year
    
    @classmethod
    def today(cls):
        """Alternative constructor - returns today's date"""
        # In real code, you'd get actual current date
        return cls(24, 4, 2026)
    
    @classmethod
    def from_string(cls, date_string):
        """Alternative constructor - parse from string"""
        day, month, year = map(int, date_string.split("-"))
        return cls(day, month, year)
    
    def __str__(self):
        return f"{self.day}/{self.month}/{self.year}"

# Using classmethods
date1 = Date.today()
print(f"\n--- @classmethod ---")
print(f"Today: {date1}")  # 24/4/2026

date2 = Date.from_string("25-12-2025")
print(f"From string: {date2}")  # 25/12/2025


# Real Example: Database connection manager
class DatabaseConnection:
    connections_created = 0
    max_connections = 10
    
    def __init__(self, host, user):
        self.host = host
        self.user = user
        DatabaseConnection.connections_created += 1
    
    @classmethod
    def from_config(cls, config_dict):
        """Create connection from configuration dictionary"""
        return cls(config_dict['host'], config_dict['user'])
    
    @classmethod
    def get_connection_count(cls):
        """Get total connections created"""
        return cls.connections_created
    
    @classmethod
    def is_limit_reached(cls):
        """Check if we've reached max connections"""
        return cls.connections_created >= cls.max_connections

# Using classmethod factory
config = {'host': 'localhost', 'user': 'admin'}
db1 = DatabaseConnection.from_config(config)
print(f"\nConnections created: {DatabaseConnection.get_connection_count()}")
print(f"Limit reached: {DatabaseConnection.is_limit_reached()}")


# ============================================================================
# CONCEPT 4: @staticmethod DECORATOR
# ============================================================================
"""
@staticmethod:
- Method that doesn't use CLASS or INSTANCE data
- No 'self' or 'cls' parameter
- Pure utility function grouped with class
- Called on: ClassName.method() or instance.method()

When to use:
✓ Utility functions related to the class
✓ Math calculations for the class
✓ Conversions or formatting
✓ Helper functions

Why use @staticmethod instead of just a function?
- Groups related functionality together
- Signals: "This belongs with the class"
- Namespace organization
- Might need class later (can refactor to @classmethod)

Syntax:
    @staticmethod
    def method_name(parameters):
        # No self, no cls
        # Pure computation
        # Can be called on class or instance
"""

# Example: Temperature utility class
class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        """Convert Celsius to Fahrenheit"""
        return (celsius * 9/5) + 32
    
    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        """Convert Fahrenheit to Celsius"""
        return (fahrenheit - 32) * 5/9
    
    @staticmethod
    def is_boiling(celsius):
        """Check if water boils at this temp (assuming sea level)"""
        return celsius >= 100

# Using staticmethods
print(f"\n--- @staticmethod ---")
print(f"25°C = {Temperature.celsius_to_fahrenheit(25)}°F")  # 77.0
print(f"86°F = {Temperature.fahrenheit_to_celsius(86)}°C")  # 30.0
print(f"Is 100°C boiling? {Temperature.is_boiling(100)}")   # True
print(f"Is 50°C boiling? {Temperature.is_boiling(50)}")     # False

# Can also call on instance (but weird)
temp = Temperature()
print(f"Via instance: {temp.celsius_to_fahrenheit(0)}°F")   # 32.0


# Real Example: Math utilities
class MathUtils:
    PI = 3.14159
    
    @staticmethod
    def circle_area(radius):
        """Calculate area of circle"""
        return MathUtils.PI * radius ** 2
    
    @staticmethod
    def circle_circumference(radius):
        """Calculate circumference"""
        return 2 * MathUtils.PI * radius
    
    @staticmethod
    def is_prime(n):
        """Check if number is prime"""
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

print(f"\nCircle area (r=5): {MathUtils.circle_area(5)}")     # ~78.54
print(f"Is 17 prime? {MathUtils.is_prime(17)}")              # True
print(f"Is 15 prime? {MathUtils.is_prime(15)}")              # False


# ============================================================================
# CONCEPT 5: COMPARING ALL THREE METHOD TYPES
# ============================================================================
"""
INSTANCE METHOD (self):
    def instance_method(self):
        # Access self.instance_var
        # Access self.other_instance_var
        # Works with object-specific data
        pass
    
    Usage: obj.instance_method()

CLASS METHOD (@classmethod):
    @classmethod
    def class_method(cls):
        # Access cls.class_var
        # Modify cls.class_var
        # Can create new instances
        pass
    
    Usage: ClassName.class_method() or obj.class_method()

STATIC METHOD (@staticmethod):
    @staticmethod
    def static_method():
        # No access to self or cls
        # Pure computation
        # Utility function
        pass
    
    Usage: ClassName.static_method() or obj.static_method()

Let's compare with a complete example:
"""

class Employee:
    company_name = "TechCorp"  # CLASS variable
    total_employees = 0
    
    def __init__(self, name, salary):
        self.name = name                    # INSTANCE variable
        self.salary = salary
        Employee.total_employees += 1
    
    # INSTANCE METHOD - works with object-specific data
    def get_info(self):
        """Get this employee's info"""
        return f"{self.name} earns ${self.salary}"
    
    # CLASS METHOD - works with class data
    @classmethod
    def from_annual(cls, name, annual_salary):
        """Create employee from annual salary"""
        monthly_salary = annual_salary / 12
        return cls(name, monthly_salary)
    
    # CLASS METHOD - access class data
    @classmethod
    def get_total_employees(cls):
        """Get total number of employees"""
        return cls.total_employees
    
    # STATIC METHOD - utility calculation
    @staticmethod
    def calculate_bonus(salary, bonus_percent):
        """Calculate bonus amount"""
        return salary * (bonus_percent / 100)

# Using all three types
print(f"\n--- All Three Method Types ---")

# Instance method
emp1 = Employee("Alice", 5000)
print(emp1.get_info())  # Alice earns $5000

# Class method - alternative constructor
emp2 = Employee.from_annual("Bob", 60000)
print(emp2.get_info())  # Bob earns $5000.0

# Class method - class data
print(f"Total employees: {Employee.get_total_employees()}")  # 2

# Static method - utility
bonus = Employee.calculate_bonus(5000, 10)
print(f"Bonus for $5000 at 10%: ${bonus}")  # $500


# ============================================================================
# CONCEPT 6: WHEN TO USE EACH
# ============================================================================
"""
Use INSTANCE METHODS when:
✓ Need to access/modify specific object data
✓ Each object has unique values
✓ Example: account.withdraw(100), player.take_damage(10)

Use CLASS METHODS when:
✓ Need to work with class-level data
✓ Creating alternative constructors
✓ Factory methods that create objects
✓ Need to modify class state
✓ Example: User.from_email("user@email.com"), Database.from_config(cfg)

Use STATIC METHODS when:
✓ Utility calculation not specific to any object
✓ Pure function logically grouped with class
✓ No need for class or instance data
✓ Example: MathUtils.is_prime(n), Utils.format_date(date)

Decision Tree:
                Does it need object data (self)?
                /                        \\
              YES                        NO
              |                          |
        Use Instance Method              |
                                   Does it need class data?
                                   /              \\
                                 YES              NO
                                 |                |
                          Use @classmethod   Use @staticmethod
"""

# Real Example: Game System
class Game:
    active_games = []
    
    def __init__(self, player_name, difficulty):
        self.player_name = player_name
        self.difficulty = difficulty
        self.score = 0
        Game.active_games.append(self)
    
    # Instance method - work with this game
    def add_points(self, points):
        """Add points to THIS game"""
        self.score += points
        return f"{self.player_name} now has {self.score} points"
    
    # Class method - work with all games
    @classmethod
    def get_active_games_count(cls):
        """How many games are active?"""
        return len(cls.active_games)
    
    @classmethod
    def get_top_game(cls):
        """Get game with highest score"""
        if not cls.active_games:
            return None
        return max(cls.active_games, key=lambda g: g.score)
    
    # Static method - utility
    @staticmethod
    def calculate_multiplier(difficulty):
        """Difficulty multiplier for points"""
        multipliers = {"easy": 1, "medium": 2, "hard": 3}
        return multipliers.get(difficulty, 1)

print(f"\n--- Game System Example ---")
game1 = Game("Alice", "easy")
game2 = Game("Bob", "hard")

print(game1.add_points(100))  # Instance method
print(game2.add_points(250))

print(f"Active games: {Game.get_active_games_count()}")  # Class method
top = Game.get_top_game()
print(f"Top game: {top.player_name} with {top.score} points")

print(f"Hard multiplier: {Game.calculate_multiplier('hard')}")  # Static method


# ============================================================================
# KEY TAKEAWAYS FOR STEP 3
# ============================================================================
"""
✓ INSTANCE VARIABLES: Unique to each object (self.name)
✓ CLASS VARIABLES: Shared by all objects (ClassName.shared_var)
✓ INSTANCE METHODS: Work with object data (def method(self))
✓ @classmethod: Work with class data (@classmethod def method(cls))
✓ @staticmethod: Utility functions (@staticmethod def method())

✓ Classmethods great for alternative constructors and class data
✓ Staticmethods for utilities grouped with class
✓ Choose based on what data you need to access

NEXT: Practice with exercises in 03_exercises.py
"""
