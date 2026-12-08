"""
INHERITANCE:
jab ek class dusri class ke saare attributes or methods ko access kr paye
1. Single level -> one parent class and one child class.
2. Multilevel   -> 2 parent and 2 child class
3. Hierarchial  -> one parent class and multiple child class
4. Multiple     ->  two parent(n numbers) and one child class
5. Hybrid       -> combination of two types of inheritance.
"""

# class Vehicle:  # parent class / Base Class
#     name = "Vehicle"

#     def show(self):
#         print("this is vehicle class show method")

# class ElectricCar(Vehicle):  # inheritance   #child class/derieved class
#     def hello(self):
#         print("this is electricCar class...")

# obj = ElectricCar()
# obj.show()
# obj.hello()

# class Vehicle:
#     def __init__(self,name):
#         self.name = name
        
        
#     def show(self):
#         print(f"this is vehicle class show method and vehicle is {self.name}")

# class ElectricCar(Vehicle):
#     def __init__(self, name,battery):
#         super().__init__(name)  
#         self.battery = battery
#     def hello(self):
#         print(f"this is electricCar class... {self.name} , {self.battery}")

# obj = ElectricCar("maruti",1200)
# obj.hello()
# # obj.hello()


# 19/11
#Multi-Level Inheritance:-   in this try using less no of constructors ex2 petrol car

"""class Vehicle:

    def show(self):
        print("This is Vehicle class")

class ElectricCar(Vehicle):
    def display(self):
        print("This is ElectricCar class")

class PetrolCar(ElectricCar):
    pass

obj = PetrolCar()
obj.show()
obj.display()"""


#ex2
"""class Vehicle:
    def __init__(self,name):
        self.name = name
    
    def show(self):
        print(f"This is Vehicle class {self.name}")

class ElectricCar(Vehicle):
    def __init__(self, name, battery):
        super().__init__(name)
        self.battery =battery
    def display(self):
        print(f"This is ElectricCar class {self.name} , {self.battery}")

class PetrolCar(ElectricCar):
    def __init__(self, name, battery,mileage):
        super().__init__(name, battery)
        self.mileage = mileage

    def show2(self):
        print(f"{self.name},{self.battery} , {self.mileage}")
    

obj = PetrolCar("BMW",1200,12)
obj.show2()
obj.display()"""

#20/11
#Hierarchial
"""
class Vehicle: #parent class
    name = "Vehicle"

    def show(self):
        print("This is Vehicle class")

class ElectricCar(Vehicle): #child class 1
    def display(self):
        print("This is ElectricCar class")


class PetrolCar(Vehicle): # child class 2
    def greet(self):
        print("Hello This is PetrolCar class ")

obj = PetrolCar()
obj.show()
print(obj.name)
# obj.greet()"""



#ex 2

"""class Vehicle: #parent class
    def __init__(self,model,brand):
        self.model = model
        self.brand = brand
        

    def show(self):
        print(f"{self.model},{self.brand}")

class ElectricCar(Vehicle): #child class 1
    def __init__(self, model, brand , battery):
        super().__init__(model, brand)
        self.battery = battery

    def display(self):
        print(f"{self.model},{self.brand},{self.battery}")
        

class PetrolCar(Vehicle): # child class 2

    def __init__(self, model, brand, ltr):
        super().__init__(model, brand)
        self.ltr = ltr


    def greet(self):
        super().show()      #vehicle class ka function show() pehle run hoga
        print(f"{self.model},{self.brand},{self.ltr}")

obj = PetrolCar("M5","BMW",14)
obj.greet()
"""

# multiple 
"""
class ElectricCar:
    def show(self):
        print("this is ElectricCar class")

class PetrolCar:
    def show2(self):
        print("this is PetrolCar class")

class HybridCar(ElectricCar,PetrolCar):
    pass

obj = HybridCar()
obj.show()
obj.show2()
"""

# hybrid inheritance 
"""
class A:
    def show_a(self):
        print("This is A class")

class B(A):
    def show_b(self):
        print("This is B class")

class C(A): # Hierarchichal Inheritance
    def show_c(self):
        print("This is C class")

class D(B,C): # Multiple Inheritance  
    pass
"""