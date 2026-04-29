"""
STEP 6: EXERCISES - POLYMORPHISM
=================================

Instructions:
- Practice polymorphic designs
- Use ABC (Abstract Base Classes)
- Write functions that work with multiple types
- Complete all 10 exercises
"""

# ============================================================================
# EXERCISE 1-10: Polymorphism exercises
# ============================================================================
"""
EXERCISE 1: Create PaymentProcessor hierarchy
- PaymentProcessor (abstract): process(amount)
- CreditCardProcessor: process credit card
- PayPalProcessor: process PayPal
- BitcoinProcessor: process Bitcoin
- Function process_payment(processor, amount) works with all

EXERCISE 2: Create DatabaseConnector hierarchy
- DatabaseConnector (abstract): connect(), query()
- MySQLConnector, PostgresConnector, MongoConnector
- Function execute_query(connector, query) works with all

EXERCISE 3: Create NotificationSender hierarchy
- NotificationSender (abstract): send(message)
- EmailSender, SMSSender, PushNotificationSender
- Function notify(sender, message) works with all

EXERCISE 4: Create FileHandler hierarchy
- FileHandler (abstract): read(), write(data)
- JSONHandler, CSVHandler, XMLHandler
- Function save_data(handler, data, filename)

EXERCISE 5: Create Logger hierarchy
- Logger (abstract): log(message)
- FileLogger, ConsoleLogger, DatabaseLogger
- Function log_event(logger, event)

EXERCISE 6: Create CacheStrategy hierarchy
- CacheStrategy (abstract): get(key), set(key, value)
- DictCache, RedisCache, MemcachedCache
- Function cache_data(strategy, key, value)

EXERCISE 7: Create SortAlgorithm hierarchy
- SortAlgorithm (abstract): sort(data)
- BubbleSort, QuickSort, MergeSort
- Function sort_with_algorithm(algo, data)

EXERCISE 8: Create Renderer hierarchy
- Renderer (abstract): render(content)
- HTMLRenderer, PDFRenderer, JSONRenderer
- Function generate_output(renderer, content)

EXERCISE 9: Create Validator hierarchy
- Validator (abstract): validate(data)
- EmailValidator, PhoneValidator, URLValidator
- Function validate_input(validator, input_data)

EXERCISE 10: Create GameNPC hierarchy
- GameNPC (abstract): act(game_state)
- WarriorNPC, MageNPC, RangerNPC, HealerNPC
- Function game_turn(npcs_list, game_state)
"""

from abc import ABC, abstractmethod

# WRITE YOUR SOLUTIONS HERE:
# Start with Exercise 1 and complete one by one
class PaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount):
        pass

class CreditCardProcessor(PaymentProcessor):
    def process(self, amount):
        print(f"Processing credit card payment of ${amount}")

class PayPalProcessor(PaymentProcessor):
    def process(self, amount):
        print(f"Processing PayPal payment of ${amount}")

class BitcoinProcessor(PaymentProcessor):
    def process(self, amount):
        print(f"Processing Bitcoin payment of ${amount}")

def process_payment(processor, amount):
    processor.process(amount)

creditcardProcessor = CreditCardProcessor()
paypalProcessor = PayPalProcessor()
bitcoinProcessor = BitcoinProcessor()
print("\n--- Exercise 1: Payment Processors ---")
process_payment(creditcardProcessor, 100)
process_payment(paypalProcessor, 200)
process_payment(bitcoinProcessor, 300)    