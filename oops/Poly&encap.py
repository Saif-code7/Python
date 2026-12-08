#POLYMORPHISM - Method Overriding (two methods of different class but of same name)
"""
class A:
    def show(self):
        print("This is Parent class A")

class B(A):
    def show(self):
        print("This is Child class B")

obj = B()
obj.show()
"""

# Encapsulation

class Student:
    def __init__(self):
        self.name = "Tanishq"# Public Attribute
        self._age = 24       # protected Attribute not in python
        self.__marks = 70    # private Attribute (private attribute 
                             # cannot be directly accessed outside the class)                       
        
    def get_marks(self):   # Getter Method
        print(self.__marks)

    def set_marks(self,marks): # Setter Method
        self.__marks = marks


    def __secret(self):     # private Method 
        print("This is Private method")

    def show(self):
        self.__secret()

obj = Student()
obj.set_marks(98)
print(obj.name)
print(obj._age)
# print(obj.__marks)
obj.get_marks()
obj.show()




# alg function banana hoga and print it)