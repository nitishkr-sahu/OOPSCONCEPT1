"""
STEP 1: EXERCISES - CLASSES & OBJECTS
======================================

Instructions:
- Write code to solve each exercise
- Run it and test it
- Don't look at solutions immediately - try to figure it out
- Once you complete all exercises, you understand STEP 1 ✓

Start from Exercise 1 and move forward one by one.
"""

# ============================================================================
# EXERCISE 1: Create a Student class
# ============================================================================
"""
Create a Student class with:
- __init__() that takes: name, student_id, gpa
- A method called study() that returns: "{name} is studying"
- A method called get_info() that returns all student info

Example:
student = Student("Alice", 101, 3.8)
print(student.study())       # Alice is studying
print(student.get_info())    # Should show all info
"""

# Write your code here:
class Student:
    def __init__(self, name, student_id, gpa):
        self.name=name
        self.student_id = student_id
        self.gpa = gpa

    def study(self):
        return f"{self.name} is studying"
    
    def get_info(self):
        return f"{self.name}, {self.student_id}, {self.gpa}" 
    
student = Student("Alice", 101, 3.8);
print(student.study());
print(student.get_info());    



# ============================================================================
# EXERCISE 2: Create a Book class
# ============================================================================
"""
Create a Book class with:
- __init__() that takes: title, author, pages, year_published
- A method read_page() that adds 1 to current page
- Instance variable for current_page (starts at 0)
- A method progress() that returns: "Reading page 5 of 300 (1%)"
- A method is_finished() that returns True if you've read all pages

Example:
book = Book("Python Guide", "John Doe", 300, 2024)
print(book.progress())     # Reading page 0 of 300 (0%)
book.read_page()
book.read_page()
print(book.progress())     # Reading page 2 of 300 (0%)
print(book.is_finished())  # False
"""

# Write your code here:
class Book:
    def __init__(self, title, author, pages, year_published):
        self.title = title
        self.author = author
        self.pages =pages
        self.year_published = year_published

        self.current_page = 0

    def read_page(self, read_pages=None):
        if read_pages is None:
            self.current_page +=1
        else: self.current_page += read_pages

    def progrees(self):
        return f"Reading page {self.current_page} of {self.pages} {self.current_page * 100 // self.pages}%"  

    def is_finished(self):
        return self.current_page == self.pages

book = Book("Python Guide", "John Doe", 300, 2024)
print(book.progrees())
book.read_page()
book.read_page(100)

print(book.progrees())
book.is_finished()



# ============================================================================
# EXERCISE 3: Create a Circle class
# ============================================================================
"""
Create a Circle class with:
- __init__() that takes: radius
- A method area() that returns the area of circle
- A method circumference() that returns circumference
- A method scale(factor) that multiplies radius by factor

Formula:
- Area = π * r²
- Circumference = 2 * π * r

Example:
circle = Circle(5)
print(circle.area())          # ~78.54
print(circle.circumference()) # ~31.42
circle.scale(2)
print(circle.area())          # Should be bigger
"""

# Write your code here:
import math
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * math.pow(self.radius, 2)
    def circumference(self):
        return math.pi * 2 * self.radius
    def scale(self, factor):
        self.radius *= factor


circle = Circle(5)
print(float(circle.area()))
print(float(circle.circumference()))
circle.scale(2)
print(circle.area())



# ============================================================================
# EXERCISE 4: Create a Temperature class
# ============================================================================
"""
Create a Temperature class with:
- __init__() that takes: celsius (starting temperature)
- A method to_fahrenheit() that returns F = (C × 9/5) + 32
- A method to_kelvin() that returns K = C + 273.15
- A method set_celsius(temp) that changes the temperature
- A method describe() that returns "Hot" if > 30C, "Warm" if > 15C, "Cold" if <= 15C

Example:
temp = Temperature(25)
print(temp.to_fahrenheit())  # 77.0
print(temp.describe())       # Warm
temp.set_celsius(35)
print(temp.describe())       # Hot
"""

# Write your code here:
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return (self.celsius * 9/5) + 32

    def to_kelvin(self):
        return self.celsius + 273.15

    def set_celsius(self, celsius):
        self.celsius =  celsius

    def describe(self):
        if self.celsius > 30:
            return 'Hot'  # Also capitalized to match exercise requirement
        elif self.celsius > 15:
            return 'Warm'
        else:
            return 'Cold'
        
temp = Temperature(25)
print(temp.to_fahrenheit())  # 77.0
print(temp.describe())       # Warm
temp.set_celsius(35)
print(temp.describe())     
            
                



# ============================================================================
# EXERCISE 5: Create a Rectangle class
# ============================================================================
"""
Create a Rectangle class with:
- __init__() that takes: width, height
- A method area() that returns width * height
- A method perimeter() that returns 2 * (width + height)
- A method scale(factor) that multiplies both width and height
- A method is_square() that returns True if width == height

Example:
rect = Rectangle(10, 5)
print(rect.area())      # 50
print(rect.perimeter()) # 30
print(rect.is_square()) # False
rect.scale(2)           # Now 20 x 10
print(rect.area())      # 200
"""

# Write your code here:



# ============================================================================
# EXERCISE 6: Create a Person class
# ============================================================================
"""
Create a Person class with:
- __init__() that takes: name, birth_year
- A method age(current_year) that calculates current age
- A method introduce() that returns "Hi, I'm {name} and I'm {age} years old"
- A method celebrate_birthday() that increases age by 1
- Instance variable for birth_year

Example:
person = Person("Bob", 1995)
print(person.introduce())  # Hi, I'm Bob and I'm 29 years old (if year is 2024)
person.celebrate_birthday()
# ... should now be 30
"""

# Write your code here:



# ============================================================================
# EXERCISE 7: Create a ShoppingCart class
# ============================================================================
"""
Create a ShoppingCart class with:
- __init__() that takes: customer_name
- Instance variable items (empty list to start)
- A method add_item(item_name, price) that adds item to cart
- A method remove_item(item_name) that removes item from cart
- A method total_price() that returns sum of all prices
- A method show_items() that prints all items
- A method checkout() that returns a receipt

Example:
cart = ShoppingCart("Alice")
cart.add_item("Apple", 1.50)
cart.add_item("Banana", 0.75)
print(cart.total_price())  # 2.25
cart.show_items()
cart.checkout()            # Receipt
"""

# Write your code here:
class ShoppingCart:
    def __init__(self, customer_name):
        self.customer_name = customer_name

        self.items = []

    def add_item(self, item_name,price):
        self.items.append((item_name, price))    

    def remove_item(self, item_name):
        self.items.pop(item_name)  

    def total_price(self):
        total = 0
        for item_name, price in self.items:
            total += price
        return total
    def show_items(self):
        for item_name, price in self.items:
            print(f"{item_name}: ${price:.2f}")

    def checkout(self):
        receipt = f"Receipt for {self.customer_name}\n"
        receipt += "-------------------------\n"
        for item_name, price in self.items:
            receipt += f"{item_name}: ${price:.2f}\n"
        receipt += "-------------------------\n"
        receipt += f"Total: ${self.total_price():.2f}\n"
        return receipt
    

cart = ShoppingCart("Alice")
cart.add_item("Apple", 1.50)
cart.add_item("Banana", 0.75)
print(cart.total_price())  # 2.25
cart.show_items()
cart.checkout()            # Receipt   









# ============================================================================
# EXERCISE 8: Create a Timer class
# ============================================================================
"""
Create a Timer class with:
- __init__() that takes: duration_seconds
- A method start() that prints "Timer started for X seconds"
- A method stop() that prints "Timer stopped"
- A method remaining() that returns seconds remaining
- Instance variable is_running (tracks if timer is running)
- A method tick() that decreases remaining time by 1 second

Example:
timer = Timer(10)
timer.start()              # Timer started for 10 seconds
timer.tick()
timer.tick()
print(timer.remaining())   # 8
timer.stop()               # Timer stopped
"""

# Write your code here:

class Timer:
    def __init__(self, duration_seconds):
        self.duration_seconds = duration_seconds

        self.is_running = False

    def __str__(self):
        return f"Timer(duration_seconds={self.duration_seconds}, is_running={self.is_running})"

    def start(self):
        self.is_running = True
        print(f"Timer started for {self.duration_seconds}")

    def stop(self):
        self.is_running = False
        print("Timer stopped") 

    def tick(self):
        self.duration_seconds -=1   

    def remaining(self):
        return self.duration_seconds


timer = Timer(10)
timer.start()              # Timer started for 10 seconds
timer.tick()
timer.tick()
print(timer.remaining())   # 8
timer.stop()   
print(timer)                           


# ============================================================================
# EXERCISE 9: Create a Music Player class
# ============================================================================
"""
Create a MusicPlayer class with:
- __init__() that takes: current_song (optional)
- A method play(song_name) that sets current song and prints "Now playing: {song}"
- A method stop() that prints "Music stopped"
- A method pause() that prints "Music paused"
- A method resume() that prints "Music resumed"
- A method get_now_playing() that returns current song or "Nothing playing"

Example:
player = MusicPlayer()
print(player.get_now_playing())  # Nothing playing
player.play("Song A")            # Now playing: Song A
player.pause()                   # Music paused
player.resume()                  # Music resumed
"""

# Write your code here:



# ============================================================================
# EXERCISE 10: Create a Pet class
# ============================================================================
"""
Create a Pet class that is a more realistic pet simulator with:
- __init__() that takes: name, pet_type (dog/cat/bird)
- Instance variables: hunger (starts at 50), energy (starts at 50), happiness (starts at 50)
- A method feed() that reduces hunger by 30 (min 0)
- A method play() that increases happiness by 20 but increases hunger by 10
- A method sleep() that increases energy by 40 (max 100) but reduces hunger by 5
- A method status() that prints current hunger, energy, happiness levels
- A method get_feeling() that returns "Happy" if happiness > 70, "Okay" if > 40, "Sad" if <= 40

Example:
pet = Pet("Buddy", "dog")
pet.status()               # Shows initial values
pet.play()
pet.play()
pet.feed()
pet.status()               # Updated values
print(pet.get_feeling())   # Happy
"""

# Write your code here:



# ============================================================================
# HOW TO CHECK YOUR ANSWERS
# ============================================================================
"""
1. For each exercise, run your code
2. Test it with the examples provided
3. Make sure no errors occur
4. Try to break it - what happens with negative numbers? 0? Large numbers?
5. Once confident, move to Exercise 2, then 3, etc.

COMPLETION CHECK:
When you can complete all 10 exercises without looking at solutions,
you're ready to mark STEP 1 as ✓ COMPLETE

Then move to STEP 2: Encapsulation
"""
