"""
STEP 2: EXERCISES - ENCAPSULATION
==================================

Instructions:
- Use PRIVATE attributes (__attribute) for internal data
- Use @property and @property.setter for controlled access
- Always validate data in setters
- Try to solve WITHOUT looking at the concept file
- Once you complete all exercises, you understand STEP 2 ✓

Remember: Encapsulation = Control + Validation + Security
"""

# ============================================================================
# EXERCISE 1: Create a Person class with age validation
# ============================================================================
"""
Create a Person class with:
- Private attribute: __age
- Public attributes: name
- @property age (getter) - returns __age
- @property.setter age - validates age is 0-150, raises ValueError if not
- A method birthday() that increments age

Example:
person = Person("Alice", 25)
print(person.age)     # 25
person.birthday()
print(person.age)     # 26
person.age = 150
print(person.age)     # 150
try:
    person.age = 200  # Should raise ValueError
except ValueError as e:
    print(e)
"""

# Write your code here:
class Person:
    def __init__(self, name, age):
        self.__age = age
        self.name = name

    def get_age(self):
        return self.__age
    
    @property    #decorator using
    def age(self):
        return self.__age
    
    def set_age(self, age):
        if age in range(0,150):
           self.__age = age
        else :
            raise ValueError("age can't be > 150")
        
    @age.setter    
    def age(self, age):
        if age in range(0,150):
           self.__age = age
        else :
            raise ValueError("age can't be > 150!")  

    def birthday(self):
        self.age +=1    

    def __str__(self):
        return f"{self.name}, {self.__age}"


person = Person('Alice', 25)
print(person.get_age())   #using getter acess private data
person.set_age(50)    #using 
print(person.age)  # access age like property
try:
    person.age = 170
except ValueError as e:
    print(f"Error: {e}")    
print(person.get_age())
person.birthday()
print(person, 'person')





# ============================================================================
# EXERCISE 2: Create an Email class with validation
# ============================================================================
"""
Create an Email class with:
- Private attribute: __address
- @property address (getter) - returns __address
- @property.setter address - validates email format (must contain @)
  Raise ValueError if invalid
- A method is_valid() that returns True if email has @
- A method get_domain() that returns text after @ (e.g., "gmail.com")

Example:
email = Email("john@gmail.com")
print(email.address)     # john@gmail.com
print(email.get_domain())  # gmail.com
email.address = "alice@yahoo.com"
print(email.address)     # alice@yahoo.com
try:
    email.address = "invalid_email"  # Should raise ValueError
except ValueError as e:
    print(e)
"""

# Write your code here:
class Email:
    def __init__(self, adress):
        self.__address = adress

    @property
    def address(self):
        return self.__address  

    @address.setter
    def address(self, value):
        if value.find('@') != -1:
            self.__address = value
        else :
            raise ValueError('email address is not in format')      
    
    def is_valid(self):
         return self.__address.find('@') != -1 

    def get_domain(self):
        index = self.__address.find('@')
        return self.__address[index:]        

email = Email("john@gmail.com")
print(email.address)     # john@gmail.com
print(email.get_domain())  # gmail.com
email.address = "alice@yahoo.com"
print(email.address)     # alice@yahoo.com
try:
    email.address = "invalid_email"  # Should raise ValueError
except ValueError as e:
    print(e)

# ============================================================================
# EXERCISE 3: Create a BankAccount class
# ============================================================================
"""
Create a BankAccount class with:
- Private: __balance, __account_number
- Private: __transaction_history (list)
- @property balance (getter)
- @property balance.setter - prevents negative balance
- Methods: deposit(amount), withdraw(amount)
- Both methods should validate and add to transaction history
- A method get_transactions() that returns history
- A method get_interest() that returns balance * 0.05 (5% interest)

Example:
account = BankAccount("12345", 1000)
print(account.balance)      # 1000
account.deposit(500)
print(account.balance)      # 1500
print(account.get_interest())  # 75
account.get_transactions()  # Show history
"""

# Write your code here:
class BankAccount:
    def __init__(self, account_number, balance):
        self.__balance = balance
        self.__account = account_number

        self.__transaction = []

    @property  
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, balance):
        if(balance > 0):
            self.__balance = balance
        else :
            raise ValueError('balance canot be negative')

    def deposit(self, amount):
        self.balance += amount
        self.__transaction.append(f"+{amount} deposit")

    def withdraw(self, amount):
        self.balance = self.balance - amount
        self.__transaction.append(f"-{amount} withdraw")

    def get_transactions(self):
        return self.__transaction
    def get_interest(self):
        return self.__balance * 0.05
            

account = BankAccount("12345", 1000)
print(account.balance)      # 1000
account.deposit(500)
print(account.balance)      # 1500
print(account.get_interest())  # 75
account.withdraw(200)
print(account.balance,'remaining balance')
print(account.get_interest())
account.get_transactions()  # Show history            







# ============================================================================
# EXERCISE 4: Create a Password-protected User class
# ============================================================================
"""
Create a User class with:
- Private: __username, __password, __attempts
- @property username (getter, read-only - no setter!)
- @property.setter password - validates min 8 characters
- Methods: login(password) - returns True/False, tracks attempts
- A method reset_attempts() - resets failed attempts to 0
- A method get_info() - returns username (NOT password!)
- Prevents more than 3 failed login attempts

Example:
user = User("alice", "securepass123")
print(user.username)          # alice
print(user.login("wrong"))    # False
print(user.login("securepass123"))  # True
try:
    user.password = "short"   # Should raise ValueError (< 8 chars)
except ValueError as e:
    print(e)
"""

# Write your code here:

class User:
    def __init__(self, username, password):
        self.__username = username
        if len(password) < 8:
            raise ValueError("Password must be at least 8 charachter")
        
        self.__password = password

        self.__attempts = 0


    @property
    def username(self):
        return self.__username
    
    @property
    def password(self):
        pass

    @password.setter 
    def password(self, password):
        if len(password) > 8 :
            self.__password = password
        raise ValueError("Password must be at least 8 charachter")    


    def login(self, password):
        if self.__attempts > 3:
            return False
        elif self.__password == password:
            self.__attempts = 0
            return True
        else :
            self.__attempts +=1
            return False
        

    def reset_attempts(self):
        self.__attempts = 0

    def get_info(self):
        return self.username

user = User("alice", "securepass123")
print(user.username)          # alice
print(user.login("wrong"))    # False
print(user.login("securepass123"))  # True
print(user.login("wrong"))
print(user.login("wrong"))
print(user.login("wrong"))
print(user.login("wrong"))
print(user.login("securepass123")) 
try:
    user.password = "short"    # Should raise ValueError (< 8 chars)
except ValueError as e:
    print(e)










# ============================================================================
# EXERCISE 5: Create a Product class with pricing
# ============================================================================
"""
Create a Product class with:
- Private: __price, __quantity
- Public: name, product_id
- @property price (getter)
- @property.setter price - cannot be negative, raises ValueError
- @property quantity (getter)
- @property.setter quantity - cannot be negative, raises ValueError
- @property total_value - returns price * quantity (computed)
- Methods: buy(amount), restock(amount)
- get_info() returns formatted product info

Example:
product = Product("Laptop", "P001", 999.99, 10)
print(product.total_value)   # 9999.9
product.buy(3)
print(product.quantity)      # 7
product.restock(5)
print(product.quantity)      # 12
print(product.get_info())    # Formatted info
"""

# Write your code here:
class Product:
    def __init__(self, name, product_id, price, quantity):
        self.name = name
        self.product_id = product_id

        self.__price = price
        self.__quantity = quantity

    @property
    def  price(self):
        return self.__price

    @price.setter
    def price(self, price):
        if price > 0:
            self.__price = price   
        raise ValueError('price cannot be negative')   

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, quantity):
        if quantity > 0 :
            self.__quantity = quantity
        raise ValueError('quantity cannot be negative')

    @property
    def total_value(self):
        return self.price * self.quantity
    
    def buy(self, amount):
        self.__quantity  = self.quantity - amount

    def restock(self, amount):
        self.__quantity = self.quantity + amount    

product = Product("Laptop", "P001", 999.99, 10)
print(product.total_value)   # 9999.9
product.buy(3)
print(product.quantity)      # 7
product.restock(5)
print(product.quantity)   







# ============================================================================
# EXERCISE 6: Create a Temperature class with unit conversion
# ============================================================================
"""
Create a Temperature class with:
- Private: __celsius
- @property celsius (getter)
- @property.setter celsius - validates >= -273.15 (absolute zero)
- @property fahrenheit (getter) - converts C to F
- @property.setter fahrenheit - sets from F
- @property kelvin (getter) - converts to K
- @property.setter kelvin - sets from K
- A method to_dict() that returns all three units

Example:
temp = Temperature(25)
print(temp.celsius)      # 25
print(temp.fahrenheit)   # 77.0
print(temp.kelvin)       # 298.15
temp.fahrenheit = 32     # Set to freezing
print(temp.celsius)      # 0
print(temp.to_dict())    # {'celsius': 0, 'fahrenheit': 32, 'kelvin': 273.15}
"""

# Write your code here:
import math



# ============================================================================
# EXERCISE 7: Create a Student class with grade tracking
# ============================================================================
"""
Create a Student class with:
- Private: __grades (dict), __name
- @property name (getter, read-only)
- @property average (getter) - calculates average of all grades
- @property gpa (getter) - uses scale: A=4, B=3, C=2, D=1, F=0
  Grade >= 90 = A, >= 80 = B, >= 70 = C, >= 60 = D, < 60 = F
- Methods: add_grade(subject, grade) - validates 0-100
- get_grades() - returns copy of all grades
- get_passing_subjects() - returns subjects with grade >= 70
- get_failing_subjects() - returns subjects with grade < 70

Example:
student = Student("Bob")
student.add_grade("Math", 95)
student.add_grade("English", 75)
student.add_grade("Science", 55)
print(student.average)            # 75.0
print(student.gpa)                # ~2.33
print(student.get_passing_subjects())  # ['Math', 'English']
print(student.get_failing_subjects())  # ['Science']
"""

# Write your code here:
class Student :
    def __init__(self, name):
        self.__name = name

        self.__grades = {}

    @property
    def name(self):
        return self.__name

    def add_grade(self, subject, grade):
        if(grade in range(0,100)):
            self.__grades.update({subject : grade})
        else :raise ValueError('grade should be in 0-100 range')

    def get_grades(self):
        return list(self.__grades.values())
    
    @property
    def average(self):
        total  = sum(list((self.__grades.values())))
        return total / len(self.get_grades())
    
    def get_passing_subjects(self):
        passing_subject =[]
        for subject, grade in self.__grades.items():
            if(grade > 70):
                 passing_subject.append(subject)
        return passing_subject
    
student = Student("Bob")
student.add_grade("Math", 95)
student.add_grade("English", 75)   
student.add_grade("Science", 55)
print(student.average)            # 75.0 
print(student.get_passing_subjects())


# ============================================================================
# EXERCISE 8: Create a Wallet class
# ============================================================================
"""
Create a Wallet class with:
- Private: __balance, __currency
- Private: __transaction_limit (default 10000)
- @property balance (getter, read-only)
- @property currency (getter, read-only)
- @property transaction_limit (getter and setter) - cannot be < 100
- Methods: add_money(amount) - validates > 0 and <= limit
- remove_money(amount) - validates amount <= balance and <= limit
- transfer(amount, other_wallet) - transfers between wallets
- A method get_history() - returns formatted transaction history
- A method reset_limit(new_limit) - validates and updates limit

Example:
wallet1 = Wallet(500, "USD")
wallet2 = Wallet(200, "USD")
print(wallet1.balance)           # 500
wallet1.transfer(100, wallet2)
print(wallet1.balance)           # 400
print(wallet2.balance)           # 300
wallet1.get_history()            # Show transactions
"""

# Write your code here:
class Wallet:
    def __init__(self, balance, currency):
        self.__balance = balance
        self.__currency = currency

        self.__transaction_limit = 10000
        self.__transaction_history = []

    @property
    def balance(self):
        return self.__balance
    
    @property
    def currency(self):
        return self.__currency
    
    @property
    def transaction_limit(self):
        return self.__transaction_limit
    
    @transaction_limit.setter
    def transaction_limit(self, limit):
        if limit >= 100:
            self.__transaction_limit = limit
        else:
            raise ValueError('Limit cannot be less than 100')  

    def add_money(self, amount):
        if amount > 0 and amount <= self.transaction_limit:
            self.__balance += amount
            self.__transaction_history.append(f"+{amount}")
        else: raise ValueError("amount > 0 and < transaction_limit")

    def transfer(self, amount, wallet2):
        if(amount > 0 and amount <= self.transaction_limit):
             self.__balance -= amount
             self.__transaction_history.append(f"Transfer Out:-{amount}")
             wallet2.__balance += amount
             wallet2.__transaction_history.append(f"Transfer In:+{amount}")
        else : raise ValueError("amount > 0 and < transaction_limit") 

    def get_history(self):
        return self.__transaction_history
    
    def reset_limit(self, new_limit):
        self.transaction_limit = new_limit

wallet1 = Wallet(500, "USD")
wallet2 = Wallet(200, "USD")
print(wallet1.balance)           # 500
try:
    wallet1.add_money(20000)
except ValueError as e:
    print(e)    

wallet1.add_money(400)
try:
    wallet1.transfer(50, wallet2)
except ValueError as e:
    print(e)

wallet1.transfer(100, wallet2)
wallet2.add_money(300)
print(wallet1.balance)           # 400
print(wallet2.balance)           # 300
print("Wallet 1 History:", wallet1.get_history())
print("Wallet 2 History:", wallet2.get_history())









# ============================================================================
# EXERCISE 9: Create a Library Book class
# ============================================================================
"""
Create a Book class with:
- Private: __isbn, __title, __author, __pages, __current_page
- @property isbn (getter, read-only)
- @property title (getter, read-only)
- @property author (getter, read-only)
- @property current_page (getter)
- @property.setter current_page - validates 0 <= page <= total_pages
- @property progress (getter) - returns percentage read
- @property is_finished (getter) - returns True if at end
- Methods: read(pages) - advances current_page
- restart() - resets to page 0
- get_summary() - returns formatted book info with progress

Example:
book = Book("ISBN123", "Python Guide", "John Doe", 300)
print(book.progress)        # 0
book.read(50)
print(book.current_page)    # 50
print(book.progress)        # 16
print(book.is_finished)     # False
book.read(250)
print(book.is_finished)     # True
"""

# Write your code here:



# ============================================================================
# EXERCISE 10: Create a GameCharacter class (Complex)
# ============================================================================
"""
Create a GameCharacter class with:
- Private: __health (max 100), __mana (max 100), __level, __experience
- Private: __inventory (dict), __stats (dict with attack, defense, etc.)
- @property health (getter and setter) - validates 0-100, raises ValueError
- @property mana (getter and setter) - validates 0-100
- @property level (getter, read-only)
- @property experience (getter, read-only)
- @property inventory (getter) - returns copy only
- Methods: 
  - take_damage(amount) - reduces health, prevents below 0
  - cast_spell(cost) - reduces mana if available, returns True/False
  - gain_experience(exp) - adds exp, levels up at 100 exp (resets exp to 0)
  - add_item(item, quantity) - adds to inventory
  - use_item(item, quantity) - removes from inventory
  - get_info() - returns formatted character info with all stats

Example:
char = GameCharacter("Warrior", level=1)
print(char.health)          # 100
print(char.level)           # 1
char.take_damage(25)
print(char.health)          # 75
char.gain_experience(100)
print(char.level)           # 2
char.add_item("potion", 5)
print(char.inventory)       # {'potion': 5}
char.get_info()             # Complete status
"""

# Write your code here:



# ============================================================================
# HOW TO CHECK YOUR ANSWERS
# ============================================================================
"""
1. For each exercise, run your code
2. Test it with the examples provided
3. Make sure no errors occur
4. Try edge cases:
   - Negative values (should fail)
   - Boundary values (min/max)
   - Invalid types
5. Once confident, move to next exercise

COMPLETION CHECK:
When you can complete all 10 exercises without looking at solutions,
you're ready to mark STEP 2 as ✓ COMPLETE

Then move to STEP 3: Class Variables & Methods
"""
