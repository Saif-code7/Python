# Data Abstraction

from abc import ABC , abstractmethod
class parent(ABC) : #Abstract class/ Template class

    @abstractmethod
    def show(self):
        pass
        
    # @abstractmethod
    def display(self):
        print("this is display funct...")

class Child(parent):
    def show(self):
        print("This is child class...")

obj = Child()
obj.show()
obj.display()

# ex - 2
from abc import ABC , abstractmethod
class Payment(ABC) : #Abstract class/ Template class
    @abstractmethod
    def pay(self,amount):
        pass

    def show(self):
        print("this is Parent class")

class UPI(Payment):
    def pay(self, amount):
        self.amount = amount #Instance Attribute
        print(f"Amount is {self.amount}")

class Card(Payment):
    def pay(self, amount):
        self.amount = amount # Instance Attribute
        print(f"Amount is {self.amount}")

    def details(self):
        print("this is Card Class")

obj = Card()
obj.pay(1000)
obj.details()

