"""
STEP 4: EXERCISES - INHERITANCE
================================

Instructions:
- Use inheritance to extend parent classes
- Practice method overriding and super()
- Build hierarchies (parent → child → grandchild if needed)
- Complete all 10 exercises before moving to STEP 5
"""

# ============================================================================
# EXERCISE 1: Create a Vehicle hierarchy
# ============================================================================
"""
Create a hierarchy:
- Vehicle (parent): brand, model, year
  - __init__(brand, model, year)
  - describe() - returns vehicle description
  - max_speed() - returns "Unknown"
- Car (child of Vehicle): num_doors
  - __init__(brand, model, year, num_doors)
  - describe() - includes doors info
  - max_speed() - returns 200
- Motorcycle (child of Vehicle): has_sidecar
  - __init__(brand, model, year, has_sidecar)
  - describe() - includes sidecar info
  - max_speed() - returns 250

Example:
car = Car("Toyota", "Camry", 2024, 4)
print(car.describe())     # Toyota Camry (2024) - 4 doors
print(car.max_speed())    # 200

bike = Motorcycle("Harley", "Street 750", 2023, False)
print(bike.describe())    # Harley Street 750 (2023) - No sidecar
print(bike.max_speed())   # 250
"""

# Write your code here:
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def describe(self):
        return f"'{self.brand}' '{self.model}' ({self.year})"
    def max_speed(self):
        return int(0)

class Car(Vehicle):

    def __init__(self, brand, model, year, num_door):
        super().__init__(brand, model, year)
        self.num_door = num_door

    def describe(self):
        return f"{super().describe()} - {self.num_door}"

    def max_speed(self):
        return int(200)
    


class Motorcycle(Vehicle):
    def __init__(self, brand, model, year, side_bar):
        super().__init__(brand, model, year)
        self.side_bar = side_bar   

    def describe(self):
        if self.side_bar:
            return f"{super().describe()} - {"side bar"}"
        else :
            return f"{super().describe()} - {"No sidebar"}"  

    def max_speed(self):
        return int(250)


car = Car("Toyota", "Camry", 2024, 4)
print(car.describe())     # Toyota Camry (2024) - 4 doors
print(car.max_speed())    # 200

bike = Motorcycle("Harley", "Street 750", 2023, False)
print(bike.describe())    # Harley Street 750 (2023) - No sidecar
print(bike.max_speed())   # 250

# ============================================================================
# EXERCISE 2: Create an Employee hierarchy
# ============================================================================
"""
Create a hierarchy:
- Employee (parent): emp_id, name, salary
  - __init__(emp_id, name, salary)
  - get_info() - returns employee info
  - annual_bonus() - returns salary * 0.1
- FullTimeEmployee (child): benefits (list)
  - __init__(emp_id, name, salary, benefits=[])
  - get_info() - includes benefits
  - annual_bonus() - returns salary * 0.15
- PartTimeEmployee (child): hours_per_week
  - __init__(emp_id, name, hourly_rate, hours_per_week)
  - get_info() - shows hourly rate and hours
  - annual_bonus() - returns 0 (no bonus)

Example:
ft_emp = FullTimeEmployee("E001", "Alice", 50000, ["Health", "401k"])
print(ft_emp.get_info())       # Alice - $50000 (Full-time)
print(ft_emp.annual_bonus())   # 7500

pt_emp = PartTimeEmployee("E002", "Bob", 25, 20)
print(pt_emp.get_info())       # Bob - $25/hour, 20 hrs/week
print(pt_emp.annual_bonus())   # 0
"""

# Write your code here:
class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def get_info(self):
        return f"{self.name}"

    def annual_bonus(self):
        return int(0)

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, salary, benefits):
        super().__init__(emp_id, name)
        self.salary = salary
        self.benefits = benefits

    def get_info(self):
        return f"{super().get_info()} (Full-time)"    
    
    def annual_bonus(self):
        return self.salary * 0.15
    
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hourly_rate, hours_per_week):
        super().__init__(emp_id, name)
        self.hourly_rate = hourly_rate
        self.hours_per_week = hours_per_week    

    def get_info(self):
        return f"{super().get_info()}, ${self.hourly_rate}/hour ,{self.hours_per_week}hrs/week"   
        
ft_emp = FullTimeEmployee("E001", "Alice", 50000, ["Health", "401k"])
print(ft_emp.get_info())       # Alice - $50000 (Full-time)
print(ft_emp.annual_bonus())   # 7500        

pt_emp = PartTimeEmployee("E002", "Bob", 25, 20)
print(pt_emp.get_info())       # Bob - $25/hour, 20 hrs/week
print(pt_emp.annual_bonus())   # 0                


# ============================================================================
# EXERCISE 3: Create a Bank Account hierarchy
# ============================================================================
"""
Create a hierarchy:
- BankAccount (parent): account_num, holder, balance
  - __init__(account_num, holder, balance=0)
  - deposit(amount) - add to balance
  - withdraw(amount) - remove from balance (if sufficient)
  - get_interest() - returns balance * 0.02
- SavingsAccount (child): interest_rate
  - __init__(account_num, holder, balance, interest_rate=0.03)
  - get_interest() - returns balance * interest_rate
  - add_interest() - adds interest to balance
- CheckingAccount (child): monthly_fee
  - __init__(account_num, holder, balance, monthly_fee=10)
  - get_interest() - returns 0 (no interest)
  - charge_fee() - subtracts fee from balance

Example:
savings = SavingsAccount("S001", "Alice", 1000, 0.05)
print(savings.get_interest())   # 50.0
savings.add_interest()
print(savings.balance)          # 1050.0

checking = CheckingAccount("C001", "Bob", 500, 25)
checking.charge_fee()
print(checking.balance)         # 475
"""

# Write your code here:
class BankAccount:
    def __init__(self, account_num, holder, balance =0):
        self.account_num = account_num
        self.holder = holder
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError('Amount cannot be negative')

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            raise ValueError('Deposit amount cannot be negative')
        
    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance -= amount
        else : raise ValueError('Insufficient Balance')    

    def get_balance(self):
        return self.__balance
    
    def get_interest(self):
        return self.__balance * 0.02
    
class SavingsAccount(BankAccount):
    def __init__(self, account_num, holder, balance, interest_rate = 0.03):
        super().__init__(account_num, holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_interest()
        self.deposit(interest)
    def get_interest(self):
        return super().get_balance() * self.interest_rate

savings = SavingsAccount("S001", "Alice", 1000, 0.05)
print(f"Balance: {savings.get_balance()}")       
print(f"Interest: {savings.get_interest()}")   # 50.0
savings.add_interest()
print(f"Balance after interest: {savings.get_balance()}")  # 1050.0 

              







# ============================================================================
# EXERCISE 4: Create an Animal hierarchy
# ============================================================================
"""
Create a hierarchy:
- Animal (parent): name, age
  - __init__(name, age)
  - speak() - returns "{name} makes a sound"
  - eat(food) - returns "{name} is eating {food}"
  - age_up() - increases age by 1
- Herbivore (child): favorite_plant
  - speak() - returns "{name} bleats"
  - eat(food) - returns "{name} is eating grass"
- Carnivore (child): favorite_meat
  - speak() - returns "{name} roars"
  - eat(food) - returns "{name} is hunting"
- Omnivore (child): None
  - speak() - returns "{name} growls"
  - eat(food) - returns "{name} eats anything"

Example:
cow = Herbivore("Bessie", 5)
print(cow.speak())             # Bessie bleats
print(cow.eat("grass"))        # Bessie is eating grass

lion = Carnivore("Simba", 3)
print(lion.speak())            # Simba roars
print(lion.eat("meat"))        # Simba is hunting
"""

# Write your code here:




# ============================================================================
# EXERCISE 5: Create a Student hierarchy
# ============================================================================
"""
Create a hierarchy:
- Student (parent): name, student_id, gpa
  - __init__(name, student_id, gpa)
  - get_info() - returns student info
  - study(hours) - returns "{name} studied for {hours} hours"
- UndergraduateStudent (child): year (1-4)
  - __init__(name, student_id, gpa, year)
  - get_info() - includes year
  - get_tuition() - returns 10000 + (year-1)*1000
- GraduateStudent (child): thesis_topic
  - __init__(name, student_id, gpa, thesis_topic)
  - get_info() - includes thesis
  - get_tuition() - returns 15000
  - submit_thesis() - returns "Thesis on {topic} submitted"

Example:
undergrad = UndergraduateStudent("Alice", "U001", 3.8, 3)
print(undergrad.get_info())    # Alice (Year 3) - GPA: 3.8
print(undergrad.get_tuition()) # 12000

grad = GraduateStudent("Bob", "G001", 3.9, "AI")
print(grad.get_info())         # Bob (Thesis: AI) - GPA: 3.9
print(grad.submit_thesis())    # Thesis on AI submitted
"""

# Write your code here:



# ============================================================================
# EXERCISE 6: Create a Shape hierarchy
# ============================================================================
"""
Create a hierarchy:
- Shape (parent): color
  - __init__(color)
  - describe() - returns "{color} shape"
  - area() - returns 0
  - perimeter() - returns 0
- Circle (child): radius
  - __init__(color, radius)
  - describe() - includes radius
  - area() - returns π*r²
  - perimeter() - returns 2*π*r
- Rectangle (child): width, height
  - __init__(color, width, height)
  - describe() - includes dimensions
  - area() - returns width*height
  - perimeter() - returns 2*(w+h)
- Triangle (child): a, b, c (sides)
  - __init__(color, a, b, c)
  - describe() - includes sides
  - area() - use Heron's formula
  - perimeter() - returns a+b+c

Example:
import math
circle = Circle("red", 5)
print(circle.describe())   # Red circle with radius 5
print(f"Area: {circle.area():.2f}")  # ~78.54

rect = Rectangle("blue", 4, 6)
print(rect.describe())     # Blue rectangle 4x6
print(f"Area: {rect.area()}")  # 24
"""

# Write your code here:
import math


# ============================================================================
# EXERCISE 7: Create a Food/Dish hierarchy
# ============================================================================
"""
Create a hierarchy:
- Food (parent): name, calories, price
  - __init__(name, calories, price)
  - describe() - returns food description
  - nutritional_value() - returns calories
- Vegetable (child): vitamin_content
  - __init__(name, calories, price, vitamin)
  - describe() - includes vitamin info
  - is_healthy() - returns True if calories < 50
- Meat (child): protein_grams
  - __init__(name, calories, price, protein)
  - describe() - includes protein
  - is_healthy() - returns True if protein > 20
- Dessert (child): sugar_grams
  - __init__(name, calories, price, sugar)
  - describe() - includes sugar
  - is_healthy() - returns calories < 200

Example:
broccoli = Vegetable("Broccoli", 30, 2.5, "C")
print(broccoli.describe())     # Broccoli - 30 cal, $2.5
print(broccoli.is_healthy())   # True

chicken = Meat("Chicken", 165, 10, 31)
print(chicken.describe())      # Chicken - 165 cal, $10
print(chicken.is_healthy())    # True

cake = Dessert("Cake", 250, 5, 30)
print(cake.is_healthy())       # False (calories too high)
"""

# Write your code here:



# ============================================================================
# EXERCISE 8: Create a Device hierarchy
# ============================================================================
"""
Create a hierarchy:
- Device (parent): brand, model, battery_percent
  - __init__(brand, model, battery=100)
  - describe() - returns device info
  - battery_status() - returns battery percentage
  - charge() - sets battery to 100
- Smartphone (child): screen_size, apps_installed
  - __init__(brand, model, battery, screen_size, apps=[])
  - describe() - includes screen size
  - install_app(app_name) - adds to apps, uses 5% battery
  - use_app(app_name, minutes) - uses battery (0.5% per min)
- Laptop (child): cpu, ram_gb
  - __init__(brand, model, battery, cpu, ram)
  - describe() - includes CPU and RAM
  - run_program(name, minutes) - uses 1% battery per minute
  - get_performance_rating() - based on CPU and RAM

Example:
phone = Smartphone("Apple", "iPhone 15", 80, 6.1)
phone.install_app("Instagram")
phone.use_app("Instagram", 30)
print(phone.describe())        # Apple iPhone 15 - 6.1"
print(phone.battery_status())  # Battery: 45% (80-5-15)

laptop = Laptop("Dell", "XPS", 90, "i7", 16)
laptop.run_program("VS Code", 60)
print(laptop.describe())       # Dell XPS - i7, 16GB RAM
print(laptop.battery_status()) # Battery: 30%
"""

# Write your code here:
class Device:
    def __init__(self, brand, model, battery_percent):
        self.brand = brand
        self.model = model
        self.battery_percent = battery_percent

    def describe(self):
        return f"{self.brand} {self.model}"

    def battery_status(self):
        return f"{self.battery_percent}%" 
    
    def charge(self):
        self.battery_percent = 100

class Smartphone(Device):
    def __init__(self, brand, model, battery_percent, screen_size):
        super().__init__(brand, model, battery_percent)
        self.screen_size = screen_size
        self.apps_installed = []  

    def describe(self):
        return f"{super().describe()} - {self.screen_size}"
    def install_app(self, app_name):
        self.apps_installed.append(app_name)
        self.battery_percent -= 5

    def use_app(self, app_name, minutes):
        if app_name in self.apps_installed:
            self.battery_percent -= 0.5 * minutes
        else:
            print(f"{app_name} is not installed")

class Laptop(Device):
    def __init__(self, brand, model, battery_percent, cpu, ram_gb):
        super().__init__(brand, model, battery_percent)
        self.cpu = cpu
        self.ram_gb = ram_gb

    def describe(self):
        return f"{super().describe()} - {self.cpu}, {self.ram_gb}GB RAM"
    def run_program(self, name, minutes):
        self.battery_percent -= 1 * minutes

    def get_performance_rating(self):
        if self.cpu == "i7" and self.ram_gb >= 16:
            return "High Performance"
        elif self.cpu == "i5" and self.ram_gb >= 8:
            return "Medium Performance"
        else:
            return "Low Performance"

phone = Smartphone("Apple", "iPhone 15", 80, 6.1)
phone.install_app("Instagram")
phone.use_app("Instagram", 30)
print(phone.describe())        # Apple iPhone 15 - 6.1"
print(phone.battery_status())  # Battery: 45% (80-5-15)
       
laptop = Laptop("Dell", "XPS", 90, "i7", 16)
laptop.run_program("VS Code", 60)
print(laptop.describe())       # Dell XPS - i7, 16GB RAM
print(laptop.battery_status()) # Battery: 30%



# ============================================================================
# EXERCISE 9: Create a Game Character hierarchy
# ============================================================================
"""
Create a hierarchy:
- Character (parent): name, health=100, mana=100, level=1
  - __init__(name, health, mana, level)
  - describe() - returns character info
  - take_damage(amount) - reduces health
  - heal(amount) - increases health (max 100)
  - level_up() - increases level, +20 health and mana
- Warrior (child): armor
  - __init__(name, health, mana, level, armor)
  - describe() - includes armor
  - take_damage(amount) - reduced by 20% due to armor
  - attack(enemy) - deals 20 damage to enemy
- Mage (child): spell_power
  - __init__(name, health, mana, level, spell_power)
  - describe() - includes spell power
  - cast_spell(mana_cost) - returns True if enough mana, uses mana
  - attack(enemy) - deals spell_power damage if mana >= 30, costs 30 mana
- Ranger (child): accuracy
  - __init__(name, health, mana, level, accuracy)
  - describe() - includes accuracy
  - shoot(enemy) - 90% chance to deal 15 damage, 100% if accuracy > 90

Example:
warrior = Warrior("Conan", 120, 50, 1, 25)
mage = Mage("Gandalf", 80, 150, 1, 40)
print(warrior.describe())      # Conan - HP: 120, Mana: 50, Level: 1, Armor: 25
warrior.attack(mage)
print(mage.describe())         # HP reduced by 20
"""

# Write your code here:



# ============================================================================
# EXERCISE 10: Create a Company/Department/Employee hierarchy (Complex)
# ============================================================================
"""
Create a three-level hierarchy:
- Company (parent class with class variables)
  - company_name, founded_year
  - List of departments
  
- Department (child of Company concept):
  - dept_name, budget, employees=[]
  - __init__(dept_name, budget)
  - add_employee(emp) - add to employees
  - total_salary() - sum of all employees
  - get_department_info() - description
  
- Employee (child of Department concept):
  - emp_id, name, salary
  - __init__(emp_id, name, salary)
  - get_info() - returns info

OR simpler version if multi-level is confusing:

Create Employee and Manager:
- Employee (parent): emp_id, name, salary
  - __init__(emp_id, name, salary)
  - work() - returns "{name} is working"
  - get_salary() - returns salary
  
- Manager (child of Employee): department, employees_managed
  - __init__(emp_id, name, salary, department)
  - employees_managed = []
  - hire(employee) - adds to list
  - work() - returns "{name} is managing {count} employees"
  - get_total_managed_salary() - sum of all managed salaries
  - give_raises(percent) - raises all managed employees
  
- Executive (child of Manager): executive_title
  - __init__(emp_id, name, salary, department, title)
  - work() - returns "{title} {name} is leading the company"
  - get_hierarchy_info() - shows all levels

Example:
emp1 = Employee("E001", "Alice", 50000)
emp2 = Employee("E002", "Bob", 45000)
manager = Manager("M001", "Charlie", 80000, "Engineering")
manager.hire(emp1)
manager.hire(emp2)
print(manager.work())                    # Charlie is managing 2 employees
print(manager.get_total_managed_salary())  # 95000
"""

# Write your code here:
class Company:
    company_name ='Infosys'
    founded_year = 2000
    departments = []

    @classmethod
    def add_department(cls, dept):
        cls.departments.append(dept)  

    @classmethod
    def get_company_info(cls):
        return f"Company: {cls.company_name}, Founded: {cls.founded_year}, Departments: {len(cls.departments)}"
    
class Department(Company):
    def __init__(self, dept_name, budget):
        self.dept_name = dept_name
        self.budget = budget
        self.employees = []
        Company.add_department(self)

    def add_employee(self, emp):
        self.employees.append(emp)

    def total_salary(self):
        return sum(emp.salary for emp in self.employees)   
    def get_department_info(self):
        return f"Department: {self.dept_name}, Budget: {self.budget}, Employees: {self.employees}"

class Employee(Department):
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
emp1 = Employee("E001", "Alice", 50000)
emp2 = Employee("E002", "Bob", 45000)
dept = Department("Engineering", 100000)
dept.add_employee(emp1)
dept.get_department_info()                 

# ============================================================================
# HOW TO CHECK YOUR ANSWERS
# ============================================================================
"""
1. For each exercise, run your code
2. Test with provided examples
3. Check:
   ✓ Child class uses super().__init__()
   ✓ Child overrides parent methods correctly
   ✓ Each child has own specialized behavior
   ✓ isinstance() works correctly
   ✓ Polymorphism works (same method, different results)
4. Test inheritance chain

COMPLETION CHECK:
When you complete all 10 exercises,
you're ready to mark STEP 4 as ✓ COMPLETE

Then move to STEP 5: Multiple Inheritance & MRO
"""
