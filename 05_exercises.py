"""
STEP 5: EXERCISES - MULTIPLE INHERITANCE & MRO
================================================

Instructions:
- Practice multiple inheritance
- Understand MRO using __mro__
- Use mixin pattern effectively
- Complete all 10 exercises
"""

# ============================================================================
# EXERCISE 1: Create a multimedia object with multiple features
# ============================================================================
"""
Create:
- Drawable: has draw() method
- Movable: has move(x, y) method
- Resizable: has resize(size) method
- Shape class inheriting from all three

Example:
shape = Shape()
print(shape.draw())        # Drawing shape
print(shape.move(10, 20))  # Moving to 10, 20
print(shape.resize(5))     # Resizing to 5
print(Shape.__mro__)       # Show MRO
"""

# Write your code here:
class Draw():
    def draw(self):
        return f"Drawing shape"

class Move:
    def move(self, x, y):
        return f"Moving to {x, y}"

class Resize:
    def resize(self, x):
        return f"Resizing to {x}"
    
class Shape(Draw, Move, Resize):
    def __init__(self):
        pass

shape = Shape()
print(shape.draw())        # Drawing shape
print(shape.move(10, 20))  # Moving to 10, 20
print(shape.resize(5))     # Resizing to 5
print(Shape.__mro__)       # Show MRO       
            
        

# ============================================================================
# EXERCISE 2: Create document types with mixins
# ============================================================================
"""
Create:
- TimestampMixin: adds created_at timestamp
- AuthorMixin: adds author name
- VersionMixin: adds version tracking
- Document class using all three

Example:
doc = Document("Title", "John")
print(doc.created_at)
print(doc.author)
print(doc.version)
doc.increment_version()
print(doc.version)  # 2
"""

# Write your code here:
from datetime import datetime
class TimestampMixin:
    @property
    def created_at(self):
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
class AuthorMixin:
    def __init__(self, author):
        self.__author = author
    @property
    def author(self):
        return self.__author   

    @author.setter
    def author(self,author):
        self.version = author

class VersionMixin:
    def __init__(self):
        self.__version = 1
    @property
    def version(self):
        return self.__version
    
    def increment_version(self):
        self.__version += 1

class Document(TimestampMixin, AuthorMixin, VersionMixin):
    def __init__(self, title, author):
        self.title = title
        AuthorMixin.__init__(self, author)  
        VersionMixin.__init__(self)  # Initialize version to 1     
        
doc = Document("Title", "John")
print(doc.created_at)
print(doc.author)
print(doc.version)
doc.increment_version()
print(doc.version)  # 2

# ============================================================================
# EXERCISE 3: Create employee with multiple roles
# ============================================================================
"""
Create:
- Employee base class: name, salary
- DeveloperRole: can_code() method
- ManagerRole: manage_team() method
- TrainerRole: conduct_training() method
- DevManager class inheriting from all

Example:
dev_mgr = DevManager("Alice", 100000)
print(dev_mgr.can_code())          # Alice can code
print(dev_mgr.manage_team())       # Alice manages team
print(dev_mgr.conduct_training())  # Alice trains
print(DevManager.__mro__)
"""

# Write your code here:
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
class DeveloperRole:
    def can_code(self, employee):
        return f"{employee.name} can code"   

class ManagerRole:
    def manage_team(self, employee):   
        return f"{employee.name} manages team"   

class TrainerRole:
    def conduct_training(self, employee):
        return f"{employee.name} tains"  


class DevManager:
    def __init__(self,name, salary):
        self.employee = Employee(name, salary)
        self.developer = DeveloperRole()
        self.manager = ManagerRole() 
        self.trainer = TrainerRole()

    def can_code(self):
        return self.developer.can_code(self.employee)

    def manage_team(self):
        return self.manager.manage_team(self.employee)

    def conduct_training(self):
        return self.trainer.conduct_training(self.employee)   

dev_mgr = DevManager("Alice", 100000)
print(dev_mgr.can_code())          # Alice can code
print(dev_mgr.manage_team())       # Alice manages team
print(dev_mgr.conduct_training())  # Alice trains
print(DevManager.__mro__)
# ============================================================================
# EXERCISE 4: Create saveable objects with format options
# ============================================================================
"""
Create:
- Saveable: save() method
- JSONFormat: to_json() method
- CSVFormat: to_csv() method
- XMLFormat: to_xml() method
- DataRecord class using Saveable + format mixins

Example:
record = DataRecord("data.txt", "Sample")
print(record.to_json())
print(record.to_csv())
print(record.to_xml())
print(record.save())  # File saved as data.txt
"""

# Write your code here:
from typing import Protocol

class HasData(Protocol):
    data: str
class Saveable:
    def __init__(self, filename):
        self.filename = filename
    def save(self):
        return f"File save as {self.filename}"

class JSONFormatMixin:
    def to_json(self:HasData):
        return f'{{"data": "{self.data}"}}'

class CSVFormatMixin:
    def to_csv(self : HasData):
        return f'data, {self.data}'    

class XMLFormatMixin:
    def to_xml(self:HasData):
        return f'<data>{self.data}</data>'  

class DataRecord(JSONFormatMixin, CSVFormatMixin, XMLFormatMixin):
    def __init__(self, filename, data):
        self.data = data
        self.saveable = Saveable(filename)

    def save(self):
        return self.saveable.save()

record = DataRecord("data.txt", "Sample")
print(record.to_json())
print(record.to_csv())
print(record.to_xml())
print(record.save())  # File saved as data.txt

                      
      




# ============================================================================
# EXERCISE 5: Create vehicle with multiple capabilities
# ============================================================================
"""
Create:
- Powered: start_engine(), stop_engine()
- WheelBased: drive() 
- WaterBased: sail()
- AirBased: fly()
- Car class (Powered, WheelBased)
- Boat class (Powered, WaterBased)
- Amphibian class (Powered, WheelBased, WaterBased)
- FlyingCar class (all four)

Example:
amphibian = Amphibian()
print(amphibian.start_engine())
print(amphibian.drive())
print(amphibian.sail())
# No fly() since only Car/FlyingCar have it

flying_car = FlyingCar()
print(flying_car.fly())
"""

# Write your code here:



# ============================================================================
# EXERCISE 6: Create an animal with diet mixins
# ============================================================================
"""
Create:
- Animal: name, energy
- CarnivoreDict: eats_meat() - increases energy
- HerbivoreDict: eats_plants() - increases energy
- OmnivoreDict: (inherits both behaviors)
- Lion class (Animal, CarnivoreDiet)
- Sheep class (Animal, HerbivoreDict)
- Bear class (Animal, CarnivoreDict, HerbivoreDict)

Example:
lion = Lion("Simba")
print(lion.eats_meat())         # Energy increased

bear = Bear("Bruno")
print(bear.eats_meat())         # Energy increased
print(bear.eats_plants())       # Energy increased again
print(f"Bear energy: {bear.energy}")
"""

# Write your code here:
class Animal:
    def __init__(self, name):
        self.name = name
        self.energy = 0
class CarnivoreDictMixin:
    def eats_meat(self):
        self.energy +=1
        return f"Increase energy"

class HerbivoreDictMixin:
    def eats_plants(self):
        self.energy += 1
        return f"again increase energy"
class OmnivoreDict(CarnivoreDictMixin, HerbivoreDictMixin):
    pass

class Lion(Animal, CarnivoreDictMixin):
    def __init__(self, name):
        super().__init__(name)

class Sheep(Animal, HerbivoreDictMixin):
    def __init__(self, name):
        super().__init__(name)

class Bear(Animal, CarnivoreDictMixin, HerbivoreDictMixin):
    def __init__(self, name):
        super().__init__(name)                
lion = Lion("Simba")
print(lion.eats_meat())         # Energy increased

bear = Bear("Bruno")
print(bear.eats_meat())         # Energy increased
print(bear.eats_plants())       # Energy increased again
print(f"Bear energy: {bear.energy}")


# ============================================================================
# EXERCISE 7: Create serializable objects
# ============================================================================
"""
Create:
- Serializable: serialize(), deserialize()
- Loggable: log_action()
- User class with id, name, email
- AuthenticatedUser(User, Serializable, Loggable)

Example:
user = AuthenticatedUser("john", "john@email.com")
print(user.log_action("login"))
serialized = user.serialize()
print(serialized)
print(AuthenticatedUser.__mro__)
"""

# Write your code here:
class SerializableMixin:
    def serialize(self):
        return f"Serializing {self.__class__.__name__}"

    def deserialize(self, data):
        return f"Deserializing {data} into {self.__class__.__name__}"
class LoggableMixin:
    def log_action(self, action):
        return f"Logging action: {action} for {self.__class__.__name__}"
class User:
    def __init__(self, name, email):
        self.id = 0
        self.name = name
        self.email = email
class AuthenticatedUser(User, SerializableMixin, LoggableMixin):
    def __init__(self, name, email):
        super().__init__(name, email) 
        self.id +=1               
user = AuthenticatedUser("john", "john@email.com")
print(user.log_action("login"))
serialized = user.serialize()
print(serialized)
print(AuthenticatedUser.__mro__)

# ============================================================================
# EXERCISE 8: Create game object with abilities
# ============================================================================
"""
Create:
- GameObject: x, y, health
- Attackable: take_damage(amount)
- Heals: heal(amount)
- Stealthy: hide(), reveal()
- Character(GameObject, Attackable, Heals, Stealthy)

Example:
char = Character(0, 0, 100)
print(char.hide())            # Character hidden
char.take_damage(20)
print(char.health)            # 80
char.heal(10)
print(char.health)            # 90
print(Character.__mro__)
"""

# Write your code here:



# ============================================================================
# EXERCISE 9: Create payment processor with mixins
# ============================================================================
"""
Create:
- PaymentProcessor: process_payment()
- Loggable: log_transaction()
- Validatable: validate_payment()
- Notifiable: send_notification()
- AdvancedPayment(PaymentProcessor, Loggable, Validatable, Notifiable)

Methods:
- process_with_checks(amount):
  1. Validate
  2. Log attempt
  3. Process
  4. Notify success
  5. Return receipt

Example:
processor = AdvancedPayment()
receipt = processor.process_with_checks(100)
print(receipt)
"""

# Write your code here:
class PaymentProcessorMixin:
    def process_payment(self, amount):
        return f"Processing payment of ${amount}"
class LoggableMixin:
    def log_transaction(self, amount):
        return f"Logging transaction of ${amount}"
class ValidatableMixin:
    def validate_payment(self, amount):
        if amount > 0:
            return f"Payment of ${amount} is valid"
        else:
            return f"Payment of ${amount} is invalid"
class NotifiableMixin:
    def send_notification(self, message):
        return f"Sending notification: {message}"

class AdvancedPayment(PaymentProcessorMixin, LoggableMixin, ValidatableMixin, NotifiableMixin):
    def process_with_checks(self, amount):
        validation = self.validate_payment(amount)
        self.log_transaction(amount)
        if "valid" in validation:
            processing = self.process_payment(amount)
            self.send_notification("Payment successful")
            return f"{validation}\n{processing}\nPayment successful"
        else:
            self.send_notification("Payment failed")
            return f"{validation}\nPayment failed"

processor = AdvancedPayment()
receipt = processor.process_with_checks(100)
print(receipt)                            


# ============================================================================
# EXERCISE 10: Create complex system with MRO
# ============================================================================
"""
Create a complete system:
- Vehicle: start(), stop()
- Electric: charge()
- Hybrid: use_fuel()
- Autonomous: drive_auto()
- GPS: get_location()
- Car class (Vehicle)
- ElectricCar(Car, Electric)
- HybridCar(Car, Electric, Hybrid)
- FutureCar(Car, Electric, Hybrid, Autonomous, GPS)

All classes should have __init__ calling super().__init__()

Features:
- Track what was called in MRO order
- FutureCar should have all capabilities
- Test MRO shows all parent classes

Example:
future_car = FutureCar()
print(FutureCar.__mro__)
print(future_car.start())      # Vehicle.start()
print(future_car.charge())     # Electric.charge()
print(future_car.use_fuel())   # Hybrid.use_fuel()
print(future_car.drive_auto()) # Autonomous.drive_auto()
print(future_car.get_location()) # GPS.get_location()
print(future_car.stop())       # Vehicle.stop()
"""

# Write your code here:



# ============================================================================
# HOW TO CHECK YOUR ANSWERS
# ============================================================================
"""
1. Run your code
2. Check MRO with ClassName.__mro__
3. Verify all methods are accessible
4. Test that first parent is called first
5. Verify diamond problem doesn't cause issues

COMPLETION CHECK:
When complete, mark STEP 5 ✓ COMPLETE
Then move to STEP 6: Polymorphism
"""
