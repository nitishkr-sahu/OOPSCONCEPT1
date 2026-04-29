"""
STEP 3: EXERCISES - CLASS VARIABLES & METHODS
===============================================

Instructions:
- Practice using @classmethod and @staticmethod
- Understand class vs instance variables
- Complete all 10 exercises before moving to STEP 4
- Remember: @classmethod uses 'cls', @staticmethod uses no self/cls
"""

# ============================================================================
# EXERCISE 1: Create a Product class with inventory tracking
# ============================================================================
"""
Create a Product class with:
- CLASS VARIABLE: total_products (count all products created)
- CLASS VARIABLE: products_list (store all products)
- INSTANCE VARIABLES: name, price, quantity
- @classmethod get_total_products() - returns count
- @classmethod get_all_products() - returns list
- @classmethod most_expensive() - returns Product with highest price
- @staticmethod apply_discount(price, discount_percent) - returns discounted price

Example:
p1 = Product("Laptop", 999.99, 10)
p2 = Product("Mouse", 29.99, 50)
print(Product.get_total_products())      # 2
print(Product.most_expensive().name)     # Laptop
print(Product.apply_discount(100, 10))   # 90.0
"""

# Write your code here:
class Product:
    total_products = 0
    products_list = []
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        Product.total_products +=1
        Product.products_list.append({
            'name': self.name,
            'price': self.price,
            'quantity': self.quantity
        })

    @classmethod
    def get_total_products(cls):
        return cls.total_products

    @classmethod
    def get_all_products(cls):
        return cls.products_list

    @classmethod
    def most_expensive(cls):
        most_expensive_product =[]
        for product in cls.products_list:
            if not len(most_expensive_product):
                most_expensive_product =[{
                    'name':product['name'],
                    'price':product['price']
                }]
            else :
                if product['price'] > most_expensive_product[0].get('price'):
                  most_expensive_product = [{
                    'name':product['name'],
                    'price':product['price']
                }]
        return most_expensive_product        

    @staticmethod    
    def apply_discount(price, discount):
        return price * discount * 0.01
         
             
                       

        

p1 = Product("Laptop", 999.99, 10)
p2 = Product("Mouse", 29.99, 50)
p1 = Product("Laptop", 10001, 10)
print(Product.get_total_products())      # 2   
print(Product.get_all_products()) 
print(Product.most_expensive())
print(Product.apply_discount(100, 10))

        





# ============================================================================
# EXERCISE 2: Create a Car class with fleet management
# ============================================================================
"""
Create a Car class with:
- CLASS VARIABLE: fleet (dict to store all cars by ID)
- CLASS VARIABLE: total_mileage (total miles across all cars)
- INSTANCE VARIABLES: car_id, brand, model, mileage
- @classmethod add_car(car_id, brand, model) - add to fleet
- @classmethod get_car(car_id) - retrieve car by ID
- @classmethod get_fleet_size() - how many cars
- @classmethod total_fleet_mileage() - sum of all mileage
- INSTANCE METHOD: drive(miles) - increase mileage
- @staticmethod validate_car_id(car_id) - check if valid format

Example:
Car.add_car("C001", "Toyota", "Camry")
Car.add_car("C002", "Honda", "Civic")
car1 = Car.get_car("C001")
car1.drive(100)
print(Car.get_fleet_size())              # 2
print(Car.total_fleet_mileage())         # 100
"""

# Write your code here:
class Car:
    fleet ={}
    total_mileage = 0
    def __init__(self, car_id, brand, model):
        self.car_id = car_id
        self.brand = brand
        self.model = model
        self.mileage = 0


    @classmethod
    def add_car(cls, car_id, brand, model):
        car = cls(car_id, brand, model)
        cls.fleet[car_id] = car
        return car
    
    @classmethod
    def get_car(cls, car_id):
        return cls.fleet.get(car_id)
    
    @classmethod
    def get_fleet_size(cls):
        return len(cls.fleet)
    
    @classmethod
    def total_fleet_mileage(cls):
        return cls.total_mileage
    
    def drive(self, miles):
        self.mileage += miles
        Car.total_mileage += miles

    @staticmethod
    def validate_car_id(car_id):
        return car_id.startswith("C") and len(car_id) == 4

    def __str__(self):
        return f"{self.car_id, self.brand, self.model, self.mileage}"    

print(Car.add_car("C001", 'Toyota', 'Camry'))
print(Car.add_car("C002", "Honda", "Civic"))
car1 = Car.get_car("C001")
car1.drive(100)
print(Car.get_fleet_size())              # 2
print(Car.total_fleet_mileage())         # 100
car1.drive(100)  #type : ignore
print(car1)
print(Car.get_fleet_size())
print(Car.total_fleet_mileage())



# ============================================================================
# EXERCISE 3: Create a BankAccount class with bank statistics
# ============================================================================
"""
Create a BankAccount class with:
- CLASS VARIABLE: total_accounts (count)
- CLASS VARIABLE: total_balance (sum of all balances)
- INSTANCE VARIABLES: account_number, owner_name, balance
- @classmethod create_account(account_number, owner_name, initial_balance)
  Creates and returns account, updates class statistics
- @classmethod get_total_accounts() - returns count
- @classmethod get_total_balance() - returns sum
- @classmethod get_average_balance() - returns average
- INSTANCE METHOD: deposit(amount) - add money
- INSTANCE METHOD: withdraw(amount) - remove money (if sufficient funds)
- @staticmethod validate_account_number(account_number) - format check

Example:
acc1 = BankAccount.create_account("A001", "Alice", 1000)
acc2 = BankAccount.create_account("A002", "Bob", 2000)
acc1.deposit(500)
print(BankAccount.get_total_accounts())    # 2
print(BankAccount.get_average_balance())   # 1750
"""

# Write your code here:



# ============================================================================
# EXERCISE 4: Create a Student class with class tracking
# ============================================================================
"""
Create a Student class with:
- CLASS VARIABLE: all_students (list of all students)
- CLASS VARIABLE: school_name = "Riverside High"
- INSTANCE VARIABLES: name, grade, gpa
- __init__ adds student to all_students list
- @classmethod get_all_students() - returns all students
- @classmethod get_top_student() - returns highest GPA student
- @classmethod get_class_average_gpa() - average GPA
- @classmethod get_students_by_grade(grade) - filter by grade
- @staticmethod is_honor_student(gpa) - gpa >= 3.8 returns True

Example:
s1 = Student("Alice", "A", 3.9)
s2 = Student("Bob", "B", 3.5)
s3 = Student("Charlie", "A", 3.95)
print(Student.get_top_student().name)       # Charlie
print(Student.get_class_average_gpa())      # 3.783...
print(len(Student.get_students_by_grade("A")))  # 2
"""

# Write your code here:



# ============================================================================
# EXERCISE 5: Create a Game library tracker
# ============================================================================
"""
Create a Game class with:
- CLASS VARIABLE: game_library (dict: game_id -> Game)
- CLASS VARIABLE: total_hours_played (sum across all games)
- INSTANCE VARIABLES: game_id, title, hours_played
- @classmethod add_game(game_id, title, hours_played)
  Add to library, update total hours
- @classmethod get_game(game_id) - retrieve game
- @classmethod get_library_size() - how many games
- @classmethod most_played_game() - game with most hours
- INSTANCE METHOD: play(hours) - increase hours played
- @classmethod get_average_hours_per_game()
- @staticmethod minutes_to_hours(minutes) - convert

Example:
Game.add_game("G001", "The Witcher 3", 150)
Game.add_game("G002", "Elden Ring", 80)
game = Game.get_game("G001")
game.play(50)
print(Game.total_hours_played)              # 280
print(Game.most_played_game().title)        # The Witcher 3
print(Game.minutes_to_hours(120))           # 2.0
"""

# Write your code here:



# ============================================================================
# EXERCISE 6: Create a Company employee management system
# ============================================================================
"""
Create an Employee class with:
- CLASS VARIABLE: employees (dict: employee_id -> Employee)
- CLASS VARIABLE: company_name = "Tech Solutions Inc"
- CLASS VARIABLE: total_salary_expense (sum of all salaries)
- INSTANCE VARIABLES: employee_id, name, salary, department
- @classmethod hire_employee(emp_id, name, salary, dept)
  Add to employees dict, update total expense
- @classmethod get_employee(emp_id)
- @classmethod get_total_employees()
- @classmethod get_highest_paid() - employee with max salary
- @classmethod get_employees_by_department(dept) - filter by dept
- @classmethod get_average_salary()
- INSTANCE METHOD: give_raise(amount) - increase salary
- @staticmethod is_competitive_salary(salary) - salary >= 50000

Example:
Employee.hire_employee("E001", "Alice", 70000, "Engineering")
Employee.hire_employee("E002", "Bob", 45000, "HR")
emp1 = Employee.get_employee("E001")
emp1.give_raise(5000)
print(Employee.get_total_employees())       # 2
print(Employee.get_average_salary())        # 60000
"""

# Write your code here:



# ============================================================================
# EXERCISE 7: Create a Library Book system
# ============================================================================
"""
Create a Book class with:
- CLASS VARIABLE: library (dict: book_id -> Book)
- CLASS VARIABLE: total_books_loaned (count)
- INSTANCE VARIABLES: book_id, title, author, available_copies
- @classmethod add_book(book_id, title, author, copies)
  Add to library
- @classmethod get_book(book_id)
- @classmethod get_all_books()
- @classmethod most_available_book() - book with most copies
- @classmethod get_total_available() - sum of all copies
- INSTANCE METHOD: checkout() - decrease copies (if available)
- INSTANCE METHOD: return_book() - increase copies
- @classmethod get_checkout_rate() - total loaned so far
- @staticmethod format_book_info(title, author) - "title by author"

Example:
Book.add_book("B001", "Python Guide", "John Doe", 5)
Book.add_book("B002", "OOP Mastery", "Jane Smith", 3)
book = Book.get_book("B001")
book.checkout()
book.checkout()
print(Book.get_total_available())           # 6 (3 + 5)
print(book.available_copies)                # 3 (5 - 2)
"""

# Write your code here:



# ============================================================================
# EXERCISE 8: Create a Restaurant with menu and orders
# ============================================================================
"""
Create a MenuItem class with:
- CLASS VARIABLE: menu (dict: item_id -> MenuItem)
- CLASS VARIABLE: total_orders (count)
- CLASS VARIABLE: total_revenue (sum of sales)
- INSTANCE VARIABLES: item_id, name, price, quantity_sold
- @classmethod add_item(item_id, name, price)
  Add to menu
- @classmethod get_item(item_id)
- @classmethod get_menu()
- @classmethod most_popular() - most sold item
- @classmethod get_total_items() - number of items on menu
- INSTANCE METHOD: order(quantity) - sell item, update revenue
- @classmethod get_average_price()
- @classmethod get_total_revenue()
- @staticmethod calculate_tip(amount, tip_percent) - tip amount

Example:
MenuItem.add_item("M001", "Burger", 12.99)
MenuItem.add_item("M002", "Pizza", 15.99)
burger = MenuItem.get_item("M001")
burger.order(5)
pizza = MenuItem.get_item("M002")
pizza.order(3)
print(MenuItem.total_orders)                # 8
print(MenuItem.most_popular().name)         # Burger
print(MenuItem.calculate_tip(100, 15))      # 15.0
"""

# Write your code here:



# ============================================================================
# EXERCISE 9: Create a University Department system
# ============================================================================
"""
Create a Professor class with:
- CLASS VARIABLE: professors (dict: prof_id -> Professor)
- CLASS VARIABLE: department_name = "Computer Science"
- CLASS VARIABLE: total_students_taught (sum across all)
- INSTANCE VARIABLES: prof_id, name, subject, students_taught, research_papers
- @classmethod add_professor(prof_id, name, subject, students)
  Add to professors dict
- @classmethod get_professor(prof_id)
- @classmethod get_department_size() - number of professors
- @classmethod most_published() - professor with most papers
- @classmethod get_average_students_per_prof()
- INSTANCE METHOD: teach_class(num_students) - increase students taught
- INSTANCE METHOD: publish_paper() - increase papers
- @classmethod get_total_impact() - students * papers for each
- @staticmethod calculate_merit_raise(salary, papers) - bonus for papers

Example:
Professor.add_professor("P001", "Dr. Smith", "AI", 100)
Professor.add_professor("P002", "Dr. Jones", "Database", 80)
prof = Professor.get_professor("P001")
prof.publish_paper()
prof.publish_paper()
print(Professor.get_department_size())      # 2
print(Professor.most_published().name)      # Dr. Smith
"""

# Write your code here:



# ============================================================================
# EXERCISE 10: Create a Project Management system (Complex)
# ============================================================================
"""
Create a Project class with:
- CLASS VARIABLE: projects (dict: project_id -> Project)
- CLASS VARIABLE: total_budget (sum of all budgets)
- CLASS VARIABLE: completed_projects (count)
- INSTANCE VARIABLES: project_id, name, budget, status, team_members
- @classmethod create_project(pid, name, budget)
- Create and add to projects
- @classmethod get_project(project_id)
- @classmethod get_all_projects()
- @classmethod get_active_projects() - where status != "completed"
- @classmethod get_total_budget()
- @classmethod get_completed_count()
- @classmethod budget_utilization() - completed_budget / total_budget %
- INSTANCE METHOD: add_team_member(member_name)
- INSTANCE METHOD: complete_project()
  Update status to "completed", increment counter
- @classmethod get_team_size() - total members across all projects
- @staticmethod allocate_budget(total, num_projects)
  Divide budget equally

Example:
Project.create_project("PR001", "Website", 50000)
Project.create_project("PR002", "App", 75000)
proj = Project.get_project("PR001")
proj.add_team_member("Alice")
proj.add_team_member("Bob")
proj.complete_project()
print(Project.get_total_budget())           # 125000
print(Project.get_completed_count())        # 1
print(Project.get_team_size())              # 2
print(Project.allocate_budget(100000, 4))   # 25000 each
"""

# Write your code here:
class Project :
    projects ={}
    total_budget =0
    completed_projects =0
    
    def __init__(self, project_id, name, budget):
        self.project_id = project_id
        self.name = name
        self.budget = budget
        self.status = ''
        self.team_members = []
    @classmethod
    def create_project(cls, project_id, name, budget):
        project = cls(project_id, name, budget)
        project.status = 'active'
        cls.projects[project_id] = project
        cls.total_budget += budget
        return project   
    
    @classmethod
    def get_project(cls, project_id):
        return cls.projects.get(project_id)
    
    @classmethod
    def get_all_projects(cls):
        return cls.projects
    
    def add_team_member(self, member):
        self.team_members.append(member)
    
    def complete_project(self):
        self.status = 'completed'
        Project.completed_projects += 1
    
    @classmethod
    def get_completed_count(cls):
        return cls.completed_projects
    
    @classmethod
    def get_team_size(cls):
        total = 0
        for project in cls.projects.values():
            total += len(project.team_members)
        return total
    
    @classmethod
    def get_total_budget(cls):
        return cls.total_budget

    @staticmethod
    def allocate_budget(total, num_projects):
        return total / num_projects

    def __str__(self):
        return f"{self.project_id, self.name, self.budget, self.team_members, self.status}"    
    
    

Project.create_project("PR001", "Website", 50000)
Project.create_project("PR002", "App", 75000)
proj = Project.get_project("PR001")
proj.add_team_member("Alice")
proj.add_team_member("Bob")
proj.complete_project()
print(Project.get_total_budget())            # 125000
print(Project.get_completed_count())         # 1
print(Project.get_team_size())               # 2
print(Project.allocate_budget(100000, 4))    # 25000    


# ============================================================================
# HOW TO CHECK YOUR ANSWERS
# ============================================================================
"""
1. For each exercise, run your code
2. Test with provided examples
3. Check:
   ✓ Class variables are shared (modify on one, check all)
   ✓ @classmethod receives 'cls' parameter
   ✓ @staticmethod has no 'self' or 'cls'
   ✓ Can call classmethod on class and instance
   ✓ Can call staticmethod on class and instance
4. Test edge cases

COMPLETION CHECK:
When you complete all 10 exercises,
you're ready to mark STEP 3 as ✓ COMPLETE

Then move to STEP 4: Inheritance
"""
