'''
Cart.__init__()

This function creates a new shopping cart and initializes an empty list that will store the items added to the cart.

Cart.add_item(item, quantity)

This function adds an item and its quantity to the cart’s list of items and prints a message confirming the item was added.

CartFactory.create_cart()

This function creates and returns a new Cart object. It centralizes cart creation so the system can create carts consistently using the factory approach.

InventoryObserver.notify(item, quantity)

This function prints a notification message showing the updated stock level for an item. It represents an observer receiving updates from the inventory.

Inventory.__init__()

This function creates a new inventory system by initializing a dictionary to store stock counts and a list to store observers who want to receive inventory updates.

Inventory.add_observer(observer)

This function adds an observer to the inventory’s observer list so the observer can receive notifications when stock changes.

Inventory.add_item(item, quantity)

This function increases the stock count of an item in inventory. After updating stock, it triggers notifications so observers can be informed of the change.

Inventory.notify_observers(item)

This function sends stock update notifications to every registered observer by calling each observer’s notify() method with the current stock count.

PaymentStrategy.pay(amount)

This function is a placeholder for payment behavior. It forces any payment strategy class to implement its own version of payment processing.

CreditCardPayment.pay(amount)

This function processes a payment using the credit card method and prints a confirmation message.

PayPalPayment.pay(amount)

This function processes a payment using the PayPal method and prints a confirmation message.

PaymentProcessor.__init__(strategy)

This function creates a payment processor and stores the payment strategy that will be used to process payments.

PaymentProcessor.process_payment(amount)

This function processes a payment by calling the selected strategy’s pay() method.

RetailSystem.__init__()

This function builds the integrated retail system by creating the cart using CartFactory, creating a payment processor using the default credit card strategy, and creating the inventory component.

RetailSystem.add_item_to_inventory(item, quantity)

This function adds an item and quantity into the inventory by calling the inventory’s add_item() method.

RetailSystem.add_item_to_cart(item, quantity)

This function checks whether enough stock exists in inventory before adding the item to the cart. If enough stock is available, it adds the item to the cart and reduces the inventory stock. If not enough stock exists, it prints an error message.

RetailSystem.checkout(amount)

This function performs checkout by processing the payment using the payment processor for the provided total amount.

'''

# Cart Component in Factory Pattern
class Cart:
    # Manages items in the shopping cart
    def __init__(self):
        self.items = []

    def add_item(self, item, quantity):
        self.items.append((item, quantity))
        print(f"Added {quantity} {item}(s) to the cart.")

class CartFactory:
    # Factory class to create a Cart
    @staticmethod
    def create_cart():
        return Cart()

# Inventory Component in Observer Pattern
class InventoryObserver:
    # Sends notifications when inventory is updated
    def notify(self, item, quantity):
        print(f"Notification: {item} stock is now {quantity}.")

class Inventory:
    # Manages stock and notifies observers
    def __init__(self):
        self.stock = {}
        self.observers = []

    def add_observer(self, observer):
        self.observers.append(observer)

    def add_item(self, item, quantity):
        self.stock[item] = self.stock.get(item, 0) + quantity
        self.notify_observers(item)

    def notify_observers(self, item):
        for observer in self.observers:
            observer.notify(item, self.stock[item])

# Payment Component in Strategy Pattern
class PaymentStrategy:
    # Abstract class for payment strategies
    def pay(self, amount):
        raise NotImplementedError

class CreditCardPayment(PaymentStrategy):
    # Processes payment via credit card
    def pay(self, amount):
        print(f"Processing {amount} via Credit Card.")

class PayPalPayment(PaymentStrategy):
    # Processes payment via PayPal
    def pay(self, amount):
        print(f"Processing {amount} via PayPal.")

class PaymentProcessor:
    # Handles payment using a selected strategy
    def __init__(self, strategy):
        self.strategy = strategy

    def process_payment(self, amount):
        self.strategy.pay(amount)

# Main system that integrates cart, inventory, and payment
class RetailSystem:
    
    def __init__(self):
        self.cart = CartFactory.create_cart()
        self.payment_processor = PaymentProcessor(CreditCardPayment())  # Default to Credit Card Payment
        self.inventory = Inventory()

    def add_item_to_inventory(self, item, quantity):
        # Adds items to the inventory
        self.inventory.add_item(item, quantity)

    def add_item_to_cart(self, item, quantity):
        # Adds items to the cart if sufficient stock is available
        if self.inventory.stock.get(item, 0) >= quantity:
            self.cart.add_item(item, quantity)
            self.inventory.stock[item] -= quantity
        else:
            print(f"Not enough stock for {item}.")

    def checkout(self, amount):
        # Processes the payment for the cart's total amount
        self.payment_processor.process_payment(amount)

# Testing the Monolithic Retail System

# Create the retail system
retail_system = RetailSystem()

# Add items to inventory
retail_system.add_item_to_inventory("Laptop", 5)
retail_system.add_item_to_inventory("Phone", 10)

# Add items to the cart
retail_system.add_item_to_cart("Laptop", 2)
retail_system.add_item_to_cart("Phone", 1)

# Perform checkout with a total amount
retail_system.checkout(1500)
